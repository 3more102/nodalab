import json
import os
from pathlib import Path

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
import pytest
from PyQt6.QtCore import QPointF
from PyQt6.QtWidgets import QApplication

from main import MainWindow
from nodalab.ui import probes
from nodalab.ui.scene import CircuitScene

APP = QApplication.instance() or QApplication([])


@pytest.fixture
def window():
    w = MainWindow()
    w.scene._clear_all()
    yield w
    w._toggle_simulation(False)
    w.deleteLater()


def load(w, name):
    doc = Path(__file__).parents[1] / 'examples' / (name + '.csin')
    w._load_sheet_data(w.scene, json.loads(doc.read_text())['sheets'][0])
    item = next(c for c in w.scene.components if c.comp_type == 'LDR')
    w._on_component_selected(item)
    return item


def test_voltage_and_signed_current(window):
    scene = window.scene
    bat = scene.place_component('V', QPointF(), name='BAT1', value=6, node1='0', node2='s')
    r1 = scene.place_component('R', QPointF(200, 0), value=10, node1='s', node2='mid')
    r2 = scene.place_component('R', QPointF(400, 0), value=5, node1='mid', node2='0')
    bat.probes = ['V2', 'I2']
    r1.probes = ['V2', 'I1']
    r2.probes = ['V2', 'I2']
    window.run_btn.click()
    assert bat.probe_values == pytest.approx(dict(V2=6, I2=-.4))
    assert r1.probe_values == pytest.approx(dict(V2=2, I1=.4))
    assert r2.probe_values == pytest.approx(dict(V2=0, I2=-.4))
    window._toggle_simulation(False)
    assert not r2.probe_values
    probes.toggle(r2, 'I2')
    assert r2.probes == ['V2']
    assert scene.undo()
    assert scene.components[2].probes == ['V2', 'I2']


def test_manual_lux_live_and_save(window):
    sensor = load(window, 'light-divider')
    control = window.sensor_control
    window.run_btn.click()
    assert sensor.probe_values['V1'] == pytest.approx(2.499, abs=.001)
    control.slider.setValue(1000)
    window._tick_simulation()
    assert sensor.value == 100 and sensor.probe_values['V1'] < 1
    control.full.setValue(500)
    control.slider.setValue(100)
    assert sensor.value == 50
    other = CircuitScene()
    window._load_sheet_data(other, window._serialize_sheet(window.scene))
    saved = other.components[2]
    assert saved.light_full_scale == 500 and saved.value == 50
    assert saved.probes == ['V1', 'I2'] and not saved.probe_values


def test_resume_profile(window):
    sensor = load(window, 'light-cycle')
    sensor.sensor_drive['lag'] = False
    control = window.sensor_control
    control.input.setValue(35)
    assert sensor.sensor_drive['manual']
    window.run_btn.click()
    assert window._sim_mode == 'dc_tick'
    control.manual.setChecked(False)
    assert not sensor.sensor_drive['manual']
    assert window._sim_mode == 'live_transient'


@pytest.mark.parametrize('kind', ['NTC', 'PTC', 'LM35', 'FSR', 'STRAIN'])
def test_physical_control(window, kind):
    item = window.scene.place_component(kind, QPointF())
    window._on_component_selected(item)
    window.sensor_control.input.setValue(12.5)
    assert item.value == 12.5


def test_manual_light_preserves_response_time(window):
    sensor = load(window, 'light-cycle')
    sensor.probes = ['V1', 'I1']
    window.run_btn.click()
    window.simulation._tick_live_transient()
    before = window._live_state['sensor_states'][sensor.name]
    window.sensor_control.input.setValue(100)
    window.simulation._tick_live_transient()
    assert before < window._live_state['sensor_states'][sensor.name] < 100
    assert sensor.probe_values['I1'] > 0
