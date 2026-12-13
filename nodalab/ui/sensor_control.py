"""Manual physical inputs for the selected schematic sensor."""
from PyQt6.QtCore import Qt, QSignalBlocker
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QSlider, QDoubleSpinBox, QCheckBox
from nodalab.analog_parts import TEMPERATURE_RANGES
from nodalab.resistive_sensors import SENSORS, THERMAL, resistance


class SensorControl(QWidget):
    def __init__(self, window):
        super().__init__()
        self.window = window
        self.item = None
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 2, 0, 2)
        layout.setSpacing(4)
        self.label = QLabel()
        self.input = QDoubleSpinBox()
        self.full = QDoubleSpinBox()
        self.full.setRange(.01, 1e6)
        self.full.setPrefix('100 % = ')
        self.full.setSuffix(' lx')
        for box in (self.input, self.full):
            box.setKeyboardTracking(False)
        row = QHBoxLayout()
        row.addWidget(self.label)
        row.addWidget(self.input, 1)
        layout.addLayout(row)
        self.manual = QCheckBox(self.tr('Manual override'))
        self.slider = QSlider(Qt.Orientation.Horizontal)
        self.slider.setRange(0, 1000)
        self.readout = QLabel()
        for widget in (self.slider, self.readout, self.full, self.manual):
            layout.addWidget(widget)
        self.slider.sliderPressed.connect(self._snapshot)
        self.slider.valueChanged.connect(self._slide)
        self.input.valueChanged.connect(self._set)
        self.full.valueChanged.connect(self._scale)
        self.manual.toggled.connect(self._override)
        self.hide()

    def select(self, item):
        kind = item.comp_type if item else None
        self.item = None
        if kind not in SENSORS and kind not in TEMPERATURE_RANGES:
            self.hide()
            return
        spec = SENSORS.get(kind)
        light = kind == 'LDR'
        if light:
            self.full.setValue(max(item.value, item.light_full_scale))
        self.full.setVisible(light)
        low, high = ((0, self.full.value()) if light else
                     (spec.stimulus.minimum, spec.stimulus.maximum) if spec else TEMPERATURE_RANGES[kind])
        self.label.setText(self.tr('Light') if light else self.tr('Force') if kind == 'FSR'
                           else self.tr('Strain') if kind == 'STRAIN' else
                           self.tr('Ambient') if kind in THERMAL and item.sensor_drive['heating']
                           else self.tr('Temperature'))
        self.input.setRange(low, high)
        self.input.setSuffix(' ' + (spec.unit if spec else '°C'))
        self.input.setValue(item.value)
        profile = getattr(item, 'sensor_drive', {})
        self.manual.setVisible(profile.get('mode', 'constant') != 'constant')
        self.manual.setChecked(profile.get('manual', False))
        self.item = item
        self._refresh(changed=False)
        self.show()

    def _snapshot(self):
        if self.item:
            self.item.scene().push_undo()

    def _slide(self, position):
        if self.item:
            low, high = self.input.minimum(), self.input.maximum()
            self.input.setValue(low + (high-low)*position/1000)

    def _scale(self, maximum):
        if self.item:
            self._snapshot()
            ratio = self.item.value / self.item.light_full_scale
            self.item.light_full_scale = maximum
            with QSignalBlocker(self.input):
                self.input.setMaximum(maximum)
                self.input.setValue(maximum * ratio)
            self._set(self.input.value(), snapshot=False)

    def _override(self, checked):
        if self.item:
            self._snapshot()
            self.item.sensor_drive['manual'] = checked
            self._refresh()
            if not checked and self.window._sim_mode == 'dc_tick':
                # A saved manual override can start in DC. Resume in transient mode.
                self.window._toggle_simulation(False)
                self.window.run_btn.click()

    def _set(self, value, snapshot=True):
        if not self.item:
            return
        if snapshot and not self.slider.isSliderDown():
            self._snapshot()
        self.item.value = value
        if getattr(self.item, 'sensor_drive', {}).get('mode', 'constant') != 'constant':
            with QSignalBlocker(self.manual):
                self.manual.setChecked(True)
            self.item.sensor_drive['manual'] = True
        self._refresh()

    def _refresh(self, changed=True):
        item = self.item
        low, high = self.input.minimum(), self.input.maximum()
        ratio = (item.value-low)/(high-low)
        with QSignalBlocker(self.slider):
            self.slider.setValue(round(1000*ratio))
        label = f'{100*ratio:.1f}%   ·   ' if item.comp_type == 'LDR' else ''
        if item.comp_type in SENSORS:
            ohms = resistance(item.comp_type, item.value, item.sensor_params)
            label += f'R₀ = {ohms:.6g} Ω'
        self.readout.setText(label)
        self.readout.setVisible(bool(label))
        if not changed:
            return
        item.update()
        self.window._on_instrument_changed(item)
        if self.window._live_state:
            self.window._live_state.pop('pending_transient', None)
        table = self.window.prop_table
        for row in range(table.rowCount()):
            key = table.item(row, 0).text()
            tr = self.window.tr
            if key == tr('Equivalent resistance') and item.comp_type in SENSORS:
                table.item(row, 1).setText(f'{ohms:.9g} Ω')
            elif key == tr(SENSORS[item.comp_type].stimulus.label if item.comp_type in SENSORS else 'Temperature (°C)'):
                table.item(row, 1).setText(f'{item.value:g}')
