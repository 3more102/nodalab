import json
import os
from pathlib import Path

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
import pytest
from PyQt6.QtCore import QPointF
from PyQt6.QtWidgets import QApplication
from nodalab.engine import MNASolver
from nodalab.pcb import build_pcb_board
from nodalab.resistive_sensors import SENSORS, resistance
from nodalab.spice import export_netlist, parse_netlist
from nodalab.ui.dialogs.component_dialog import ComponentDialog
from nodalab.ui.document_controller import DocumentController
from nodalab.ui.scene import CircuitScene, build_engine_components_for_item, _rebuild_item_from_data
from nodalab.ui.style import COLORS

APP = QApplication.instance() or QApplication([])


@pytest.mark.parametrize('kind,x,expected', [
    ('LDR', 0, 1e6), ('LDR', 10, 10000), ('LDR', 100, 1995.2623),
    ('PTC', 25, 10000), ('PTC', 125, 13850), ('NTC', 25, 10000),
    ('NTC', 85, 1086.67), ('STRAIN', 1000, 350.7), ('STRAIN', -1000, 349.3),
])
def test_curve(kind, x, expected):
    assert resistance(kind, x) == pytest.approx(expected, rel=1e-5)


@pytest.mark.parametrize('kind', SENSORS)
def test_calibration_edit_save_pcb_spice(kind):
    scene = CircuitScene()
    item = scene.place_component(kind, QPointF(), node1='out', node2='0')
    dialog = ComponentDialog(item, COLORS)
    calibration = 120 if kind == 'SHUNT' else 1200
    expected = .12 if kind == 'SHUNT' else 1200
    next(iter(dialog.sensor_fields.values())).setValue(calibration)
    assert float(dialog.equivalent.text().split()[0]) == expected
    item.sensor_params = dialog.get_data()['sensor_params']
    sheet = DocumentController._serialize_sheet(None, scene)
    other = CircuitScene()
    DocumentController._load_sheet_data(None, other, sheet)
    loaded, = other.components
    for copy in (loaded, _rebuild_item_from_data(sheet['components'][0])):
        resistor, = build_engine_components_for_item(copy, {})
        assert resistor.R == pytest.approx(expected)
    board = build_pcb_board(other)
    assert not board.warnings
    footprint, = board.footprints
    assert [pad.net for pad in footprint.pads] == ['out', '0']
    assert str(calibration) in footprint.value
    text, warnings = export_netlist([loaded], {}, 'test')
    assert bool(warnings) == (kind == 'PTC_SWITCH')
    element, = parse_netlist(text).elements
    assert element.kind == 'R' and element.value == pytest.approx(expected)


def test_light_divider():
    data = json.loads((Path(__file__).parents[1] / 'examples/light-divider.csin').read_text())
    scene = CircuitScene()
    DocumentController._load_sheet_data(None, scene, data['sheets'][0])
    nodes = scene.extract_netlist()
    sensor = scene.components[2]
    # XMM1 adds 10 MΩ in parallel with R2.
    for lux, ohms in [(0, 1e6), (10, 10000), (100, 1995.2623)]:
        voltage = 5 / (1 + 10000 / ohms + 10000 / 1e7)
        sensor.value = lux
        parts = [part for item in scene.components if item.comp_type != 'GND'
                 for part in build_engine_components_for_item(item, nodes)]
        result = MNASolver().solve_dc(parts)
        assert result['success'], result
        assert nodes['XMM1__p2'] == '0'
        assert result['voltages'][nodes['XMM1__p1']] == pytest.approx(voltage, abs=1e-5)


def test_dark_limit_and_invalid_calibration():
    assert resistance('LDR', 0, {'dark': 1, 'r10': 25000}) == 25000
    assert resistance('NTC', 25, {'r25': float('nan')}) == 10000
    assert resistance('STRAIN', -1e12, {'gf': 1e5}) > 0


def test_edit_sensor_and_undo(monkeypatch):
    scene = CircuitScene()
    item = scene.place_component('LDR', QPointF())
    def change(dialog):
        dialog.value_spin.setValue(0)
        dialog.sensor_fields['dark'].setValue(500000)
        return dialog.DialogCode.Accepted
    monkeypatch.setattr(ComponentDialog, 'exec', change)
    scene._edit_component(item)
    assert item.value == 0 and item.sensor_params['dark'] == 500000
    scene.undo()
    restored, = scene.components
    assert restored.value == 10 and restored.sensor_params['dark'] == 1e6


def _driven(kind, **options):
    from nodalab.resistive_sensors import dynamics
    scene = CircuitScene()
    item = scene.place_component(kind, QPointF(), node1='out', node2='0')
    item.sensor_drive = dynamics(kind, options)
    part, = build_engine_components_for_item(item, {})
    return part


@pytest.mark.parametrize('adaptive', [True, False])
def test_step_in_divider_changes_native_conductance(adaptive):
    from nodalab.engine import VoltageSource, Resistor
    sensor = _driven('LDR', mode='step', target=100, delay=.01)
    components = [VoltageSource('V', 'v', '0', 5), Resistor('top', 'v', 'out', 10000), sensor]
    result = MNASolver().solve_transient(components, .02, .001, dt_max=.001, adaptive=adaptive)
    assert result['success'], result.get('error')
    assert result['voltages']['out'][0] == pytest.approx(2.5)
    assert result['voltages']['out'][-1] == pytest.approx(.831688, abs=.00001)
    assert sensor.R == 10000


def test_first_order_lag_delay_and_waveforms():
    from math import exp
    sensor = _driven('FSR', mode='step', target=5, delay=.05, lag=True, tau=.1)
    result = MNASolver().solve_transient([sensor], .15, .005)
    assert result['success'], result.get('error')
    assert result['sensors'][sensor.name]['state'][-1] == pytest.approx(5-4*exp(-1))
    assert _driven('STRAIN', mode='ramp', target=-1000, duration=2).drive.stimulus(1) == -500
    cycle = _driven('LDR', mode='cycle', target=100, duration=2).drive
    assert [cycle.stimulus(t) for t in (0, 1, 2)] == pytest.approx([10, 100, 10])


@pytest.mark.parametrize('kind,voltage,sign', [('NTC', 10, -1), ('PTC', 10, 1), ('SHUNT', .01, 1)])
def test_thermal_power_and_resume(kind, voltage, sign):
    from nodalab.engine import VoltageSource
    sensor = _driven(kind, heating=True, theta=1000, tau=.1)
    parts = [sensor, VoltageSource('V', 'out', '0', voltage)]
    solver = MNASolver()
    def run(start=0, state=None, limit=None):
        return solver.solve_transient(parts, .1-start, .001, adaptive=False,
                                      t_start=start, initial_state=state, max_steps=limit)
    whole = run()
    assert whole['success'], whole.get('error')
    trace = whole['sensors'][sensor.name]
    assert trace['watts'][0] == pytest.approx(.01)
    assert 30 < trace['state'][-1] < 34
    assert (trace['ohms'][-1]-sensor.R)*sign > 0
    split = run(limit=33)['final_state']
    rest = run(split['t'], split)
    assert rest['sensors'][sensor.name]['state'][-1] == pytest.approx(trace['state'][-1])
    assert run()['sensors'][sensor.name]['state'][0] == 25


def test_thermal_cooling_no_power_and_limit():
    from math import exp
    from nodalab.engine import VoltageSource
    sensor = _driven('SHUNT', heating=True, theta=100, tau=.1)
    solver = MNASolver()
    parts = [sensor, VoltageSource('V', 'out', '0', .2)]
    hot = solver.solve_transient(parts, .1, .001)
    assert hot['sensors'][sensor.name]['limited']
    snapshot = hot['final_state']
    # A disconnected supply removes the source after the heating interval.
    cold = solver.solve_transient([sensor], .1, .001, t_start=snapshot['t'],
        initial_state={'x': [0.], 'sensor_states': snapshot['sensor_states']})
    assert cold['sensors'][sensor.name]['state'][-1] == pytest.approx(
        25 + (snapshot['sensor_states'][sensor.name]-25)*exp(-1), rel=.0001)


def test_drive_ui_persistence_and_live_dc():
    from main import MainWindow
    window = MainWindow()
    try:
        scene = window.scene
        scene._clear_all()
        item = scene.place_component('NTC', QPointF(), node1='out', node2='0')
        dialog = ComponentDialog(item, COLORS)
        dialog.profile.setCurrentIndex(dialog.profile.findData('ramp'))
        dialog.target.setValue(60)
        dialog.heating.setChecked(True)
        item.sensor_drive = dialog.get_data()['sensor_drive']
        saved = DocumentController._serialize_sheet(None, scene)
        copy = CircuitScene()
        DocumentController._load_sheet_data(None, copy, saved)
        assert copy.components[0].sensor_drive == item.sensor_drive
        assert export_netlist([item], {}, 'test')[1]
        scene.place_component('V', QPointF(200, 0), value=5, node1='0', node2='out')
        window._toggle_simulation(True)
        assert window.simulation._sim_mode == 'live_transient'
        window.simulation._tick_live_transient()
        assert window.simulation._live_state['sensor_states'][item.name] > 25
    finally:
        window._toggle_simulation(False)
        window.close()


def test_switching_ptc_and_force_curve():
    from nodalab.engine import VoltageSource
    assert resistance('PTC_SWITCH', 65) == 10
    assert resistance('PTC_SWITCH', 75) == pytest.approx(10**2.5)
    assert resistance('PTC_SWITCH', 85) == 10000
    assert resistance('FSR', 0) == 1e7
    assert resistance('FSR', 10) == pytest.approx(1584.89319)
    part = _driven('PTC_SWITCH', heating=True, theta=100, tau=.1)
    result = MNASolver().solve_transient([part, VoltageSource('V', 'out', '0', 5)],
                                         .3, .0005, dt_max=.0005)
    trace = result['sensors'][part.name]
    assert 65 < trace['state'][-1] < 75
    assert 45 < trace['ohms'][-1] < 65


@pytest.mark.parametrize('example', ['light-cycle', 'thermal-ptc'])
def test_live_examples(example):
    data = json.loads((Path(__file__).parents[1] / f'examples/{example}.csin').read_text())
    scene = CircuitScene()
    DocumentController._load_sheet_data(None, scene, data['sheets'][0])
    nodes = scene.extract_netlist()
    parts = [part for item in scene.components if item.comp_type != 'GND'
             for part in build_engine_components_for_item(item, nodes)]
    result = MNASolver().solve_transient(parts, 1, .001, dt_max=.001)
    assert result['success'], result.get('error')
    voltage = result['voltages'][nodes['XMM1__p1']]
    if example == 'light-cycle':
        assert 2.49 < voltage[0] < 2.51 and .8 < voltage[-1] < .95
    else:
        assert 4.16 < voltage[0] < 4.17 and 4.7 < voltage[-1] < 4.9
        assert 65 < result['sensors']['R2']['state'][-1] < 75
