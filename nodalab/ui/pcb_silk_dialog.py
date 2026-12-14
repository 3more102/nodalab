"""Preview the exact one-bit artwork before adding it to a PCB."""
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QImage, QPixmap
from PyQt6.QtWidgets import (
    QCheckBox, QComboBox, QDialog, QDialogButtonBox, QDoubleSpinBox,
    QFormLayout, QLabel, QSpinBox,
)
from nodalab.pcb_silk import SILK_LAYERS, SilkImage, ink_mask, rectangles


class SilkDialog(QDialog):
    def __init__(self, image, outline, layer, parent=None):
        super().__init__(parent)
        self.setWindowTitle(self.tr('Import silkscreen image…'))
        self.image = image
        self.outline = outline
        _, _, w, h = outline
        layout = QFormLayout(self)
        self.preview = QLabel()
        self.preview.setFixedSize(360, 200)
        self.preview.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.preview.setStyleSheet('background: #111820')
        layout.addRow(self.preview)
        layout.addRow(QLabel(self.tr('White areas print as ink. Black areas stay clear.')))
        self.layer = QComboBox()
        self.layer.addItems(SILK_LAYERS)
        self.layer.setCurrentText(layer)
        layout.addRow(self.tr('Layer'), self.layer)
        self.width_field = QDoubleSpinBox()
        self.width_field.setRange(.01, min(10000, w))
        self.width_field.setValue(min(25, w * .8, h * .8 * image.width() / image.height()))
        self.pitch = QDoubleSpinBox()
        self.pitch.setRange(.01, 10)
        self.pitch.setSingleStep(.01)
        self.pitch.setValue(.15)
        for field in (self.width_field, self.pitch):
            field.setSuffix(' mm')
            field.setKeyboardTracking(False)
        layout.addRow(self.tr('Width'), self.width_field)
        layout.addRow(self.tr('Cell size'), self.pitch)
        self.threshold = QSpinBox()
        self.threshold.setRange(0, 256)
        self.threshold.setValue(128)
        layout.addRow(self.tr('Threshold'), self.threshold)
        self.invert = QCheckBox(self.tr('Invert ink'))
        layout.addRow(self.invert)
        self.status = QLabel()
        layout.addRow(self.status)
        self.buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok |
                                        QDialogButtonBox.StandardButton.Cancel)
        self.buttons.accepted.connect(self.accept)
        self.buttons.rejected.connect(self.reject)
        layout.addRow(self.buttons)
        for field in (self.width_field, self.pitch, self.threshold):
            field.valueChanged.connect(self.refresh)
        self.invert.toggled.connect(self.refresh)
        self.layer.currentTextChanged.connect(self.refresh)
        self.refresh()

    def refresh(self):
        width = self.width_field.value()
        self.ink = None
        self.preview.clear()
        ok = self.buttons.button(QDialogButtonBox.StandardButton.Ok)
        ok.setEnabled(False)
        try:
            mask = ink_mask(self.image, width, self.pitch.value(), self.threshold.value(),
                            self.invert.isChecked())
        except ValueError:
            self.status.setText(self.tr('Increase cell size or reduce image width.'))
            return
        rows, cols = mask.shape
        height = width * rows / cols
        if not mask.any():
            self.status.setText(self.tr('No ink. Adjust threshold or invert ink.'))
            return
        pixels = mask.astype('uint8') * 255
        preview = QImage(pixels.data, cols, rows, cols, QImage.Format.Format_Grayscale8)
        if self.layer.currentText() == 'B.SilkS':
            preview = preview.mirrored(True, False)
        self.preview.setPixmap(QPixmap.fromImage(preview).scaled(
            self.preview.size(), Qt.AspectRatioMode.KeepAspectRatio))
        if height > self.outline[3]:
            self.status.setText(self.tr('Image is taller than the board.'))
            return
        self.status.setText(f'{width:.2f} × {height:.2f} mm   ·   {cols} × {rows} px')
        self.ink = mask
        ok.setEnabled(True)

    def artwork(self):
        x, y, w, h = self.outline
        rows, cols = self.ink.shape
        return SilkImage(x+w/2, y+h/2, self.width_field.value(), self.layer.currentText(),
                         cols, rows, rectangles(self.ink))
