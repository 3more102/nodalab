"""Independent circuit intent for layout verification."""
import re
from PyQt6.QtWidgets import (QDialog, QDialogButtonBox, QFileDialog, QLabel,
                             QPlainTextEdit, QPushButton, QVBoxLayout)
from .mos_labels import contacts


def inverter_reference(cells, top):
    """Use device sizes only. Never infer expected wiring from extracted nets."""
    devices = {}
    for inst in cells[top]['shapes']:
        if 'ref' not in inst:
            continue
        shapes = cells[inst['ref']]['shapes']
        if (inst['cols'] != 1 or inst['rows'] != 1 or inst['scale'] != 1
                or len(contacts(shapes)) != 4):
            return ''
        kind = 'p' if any(s.get('layer') == [31, 0] for s in shapes) else 'n'
        if kind in devices:
            return ''
        metal = [s['xy'] for s in shapes if s.get('layer') == [8, 0]]
        devices[kind] = shapes[0]['xy'][2][1], metal[2][0][0] - metal[1][0][0] - 600
    if len(devices) != 2 or not re.fullmatch(r'[\w.$-]+', top, re.ASCII):
        return ''
    labels = {s['label'].lower(): s['label'] for s in cells[top]['shapes']
              if 'label' in s and s.get('layer') == [8, 25]}
    def port(*aliases):
        return next((labels[a] for a in aliases if a in labels), aliases[0])
    y, a, vdd, vss = port('out','y'), port('in','a'), port('vdd','vcc'), port('vss','gnd')
    lines = [f'.SUBCKT {top} {y} {a} {vdd} {vss}']
    for kind, rail in [('n', vss), ('p', vdd)]:
        w, length = devices[kind]
        lines.append(f'M{kind}0 {y} {a} {rail} {rail} sg13_lv_{kind}mos m=1 w={w}n l={length}n ng=1')
    return '\n'.join(lines + ['.ENDS', ''])


def reference_dialog(editor, previous):
    dialog = QDialog(editor)
    tr = editor.tr
    dialog.setWindowTitle(tr('LVS reference') + ' · ' + editor.current)
    layout = QVBoxLayout(dialog)
    note = QLabel(tr('Define the intended circuit independently of the layout. Check ports and dimensions before accepting.'))
    note.setWordWrap(True)
    layout.addWidget(note)
    text = QPlainTextEdit(previous)
    text.setPlaceholderText(tr('Enter a SPICE subcircuit or choose a template.'))
    template = inverter_reference(editor.library, editor.current) if abs(editor.canvas.units-.001)<1e-10 else ''
    if template:
        button = QPushButton(tr('Use CMOS inverter template'))
        button.clicked.connect(lambda: text.setPlainText(template))
        layout.addWidget(button)
    layout.addWidget(text)
    buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
    def browse():
        path = QFileDialog.getOpenFileName(dialog, tr('Reference schematic'), '',
                                           'SPICE (*.cdl *.spice *.sp *.cir)')[0]
        if path:
            dialog.done(2)
            dialog.external = path
    buttons.addButton(tr('Use external file…'), QDialogButtonBox.ButtonRole.ActionRole).clicked.connect(browse)
    buttons.accepted.connect(dialog.accept)
    buttons.rejected.connect(dialog.reject)
    layout.addWidget(buttons)
    dialog.resize(580, 310)
    result = dialog.exec()
    if result == 2:
        return {'path': dialog.external}
    if result and text.toPlainText().strip():
        return {'text': text.toPlainText()}
