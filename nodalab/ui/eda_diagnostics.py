"""Inline verification diagnostics and navigation for tool reports."""
import re
import xml.etree.ElementTree as ET

from PyQt6.QtCore import QCoreApplication
from PyQt6.QtGui import QColor, QTextCursor, QTextFormat
from PyQt6.QtWidgets import QHBoxLayout, QPlainTextEdit, QPushButton, QTextEdit

_COLORS = {
    'error': ('#ffd8da', '#571f2a', '#801727', '#ffe6e8'),
    'warning': ('#ffe5a1', '#503912', '#694200', '#fff1c9'),
    'ok': ('#bcf5dc', '#153f36', '#12533d', '#def6eb'),
}


def colors(widget, level):
    fg, bg, light_fg, light_bg = _COLORS[level]
    return (fg, bg) if widget.palette().base().color().lightness() < 128 else (light_fg, light_bg)


# Require severity tokens, not incidental mentions such as "treated as errors".
_SEVERITY = re.compile(
    r'(?:^|[\s:\[%(])(?P<level>fatal|error|warning|warn|advertencia|aviso)\b'
    r'(?!\(s\)|\s*[:=]\s*0\b)', re.I)
_COUNTS = re.compile(r'\b([1-9]\d*)\s+(errors?|warnings?|violations?|errores|advertencias)\b', re.I)


def severity(line):
    if match := _COUNTS.search(line):
        return 'warning' if match[2].lower().startswith(('warn', 'advert')) else 'error'
    for match in _SEVERITY.finditer(line):
        if re.search(r'\b(?:0|no|without)\s*$', line[:match.start('level')], re.I):
            continue
        return 'error' if match['level'].lower() in ('fatal', 'error') else 'warning'
    return None


def drc_details(path, limit=100):
    """Read a bounded preview of the KLayout markers. Keep the original report intact."""
    if not path:
        return []
    rules, details = {}, []
    try:
        for _, node in ET.iterparse(path):
            if node.tag == 'category' and node.findtext('name'):
                rules[node.findtext('name')] = node.findtext('description') or ''
            if node.tag != 'item':
                continue
            rule = (node.findtext('category') or '').strip("'")
            cell = node.findtext('cell') or ''
            values = [v.text or '' for v in node.findall('values/value')]
            text = ' '.join(values)
            ratio = re.search(r'ratio_percent\s*:\s*([\d.]+)', text)
            bound = re.search(r'limit_percent\s*:\s*([\d.]+)\s*\((min|max)\)', text)
            description = rules.get(rule, '')
            layer = re.search(r'global (\S+) density', description, re.I)
            if ratio and bound and layer:
                title = QCoreApplication.translate('DiagnosticLog', 'Global density')
                description = f'{layer[1]} · {title} {ratio[1]}% · {bound[2]} {bound[1]}%'
            else:
                location = next((v for v in values if v.startswith(
                    ('polygon:', 'edge:', 'edge-pair:', 'box:'))), '')
                if location:
                    description += ' · ' + location[:140]
            details.append(f'{cell} · {rule} · {description}'.strip())
            node.clear()
            if len(details) >= limit:
                break
    except (OSError, ET.ParseError):
        return []
    return details


class DiagnosticLog(QPlainTextEdit):
    def __init__(self, layout):
        super().__init__(readOnly=True)
        row = QHBoxLayout()
        self.buttons = {}
        self.locations = {}
        for level, title in [('error', self.tr('Errors')), ('warning', self.tr('Warnings'))]:
            button = QPushButton(title)
            button.clicked.connect(lambda _, key=level: self.jump(key))
            button.hide()
            self.buttons[level] = button, title
            row.addWidget(button)
        row.addStretch()
        layout.addLayout(row)
        layout.addWidget(self)

    def display(self, text, levels=None):
        self.setPlainText(text)
        levels = levels or {}
        selections = []
        self.locations = {'error': [], 'warning': []}
        previous = None
        block = self.document().begin()
        while block.isValid():
            line = block.text()
            level = levels.get(block.blockNumber()) or severity(line)
            # KPEX wraps a single message across indented lines.
            if level is None and previous in self.locations and line.startswith('        ') and line.strip():
                level = previous
            elif level in self.locations:
                self.locations[level].append(block.position())
            previous = level
            if level:
                fg, bg = colors(self, 'error' if level == 'group' else level)
                mark = QTextEdit.ExtraSelection()
                mark.cursor = QTextCursor(block)
                mark.format.setProperty(QTextFormat.Property.FullWidthSelection, True)
                mark.format.setForeground(QColor(fg))
                mark.format.setBackground(QColor(bg))
                selections.append(mark)
            block = block.next()
        self.setExtraSelections(selections)
        for key, (button, title) in self.buttons.items():
            count = len(self.locations[key])
            button.setVisible(bool(count))
            button.setText(f'{title} ({count})')
            button.setToolTip(self.tr('Jump to the next highlighted message'))

    def jump(self, level):
        positions = self.locations[level]
        cursor = self.textCursor()
        cursor.setPosition(next((p for p in positions if p > cursor.position()), positions[0]))
        self.setTextCursor(cursor)
        self.centerCursor()
        self.setFocus()
