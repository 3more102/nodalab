"""Non-loading, pin-anchored probes. Only the attachment survives a save."""
from PyQt6.QtCore import QPointF, QRectF, Qt
from PyQt6.QtGui import QColor, QFont, QPen, QPolygonF
from nodalab.analog_parts import ANALOG_PARTS
from .style import COLORS, format_si_value

_CURRENT = {'R', 'POT', 'V', 'VAC', 'FGEN', 'I', 'L', 'MULTIMETER',
            *(key for key, part in ANALOG_PARTS.items() if part.symbol == 'R')}


def options(item):
    count = len(item.all_pin_positions_scene())
    if item.comp_type == 'GND':
        count = 1
    return [f'{kind}{i}' for i in range(1, count+1)
            for kind in (('V', 'I') if item.comp_type in _CURRENT and i <= 2 else ('V',))]


def toggle(item, key):
    scene = item.scene()
    scene.push_undo()
    if key in item.probes:
        item.probes.remove(key)
    else:
        item.probes.append(key)
    item.probe_values.pop(key, None)
    scene.update()


def sample(items, pins, parts, result, live=False):
    selected = [item for item in items if getattr(item, 'probes', None)]
    if not selected:
        return
    models = {part.name: part for part in parts}

    def last(values, key):
        value = values.get(key)
        return None if value is None else float(value[-1] if live else value)

    def voltage(node):
        return 0. if node in ('0', 'gnd', 'GND') else last(result.get('voltages', {}), node)

    scenes = set()
    for item in selected:
        scenes.add(item.scene())
        item.probe_values.clear()
        part = models.get(item.name)
        for key in item.probes:
            pin = int(key[1:])
            if key.startswith('V'):
                node = pins.get(f'{item.name}__p{pin}', '')
                if item.comp_type == 'IC555':
                    node = item.timer_nodes[pin-1].strip() or node
                elif item.comp_type == 'GND':
                    node = '0'
                else:
                    node = getattr(item, f'node{pin}', '').strip() or node
                value = voltage(node)
            elif part is None:
                continue
            else:
                # Positive current enters the selected pin. Source + is pin 2.
                value = last(result.get('branch_currents', {}), item.name)
                if item.comp_type in ('V', 'VAC', 'FGEN') and value is not None:
                    value = -value
                elif item.comp_type == 'I':
                    value = part.I_val
                elif hasattr(part, 'R'):
                    a, b = voltage(part.n1), voltage(part.n2)
                    sensor = result.get('sensors', {}).get(item.name)
                    r = sensor['ohms'][-1] if sensor else part.R
                    value = (a-b)/r if a is not None and b is not None and r else None
                if pin == 2 and value is not None:
                    value = -value
            if value is not None:
                item.probe_values[key] = float(value)
    for scene in scenes:
        if scene:
            scene.update()


def draw(painter, components):
    marked = [c for c in components if c.probes]
    if not marked:
        return
    painter.save()
    painter.setRenderHint(painter.RenderHint.Antialiasing)
    font = QFont('Menlo')
    font.setPixelSize(10)
    painter.setFont(font)
    occupied = [c.sceneBoundingRect() for c in components]
    for item in marked:
        pins = item.all_pin_positions_scene()
        for key in item.probes:
            index = int(key[1:])-1
            if index >= len(pins):
                continue
            origin = pins[index]
            current = key[0] == 'I'
            color = QColor(COLORS['current' if current else 'voltage'])
            value = item.probe_values.get(key)
            reading = '—' if value is None else format_si_value(value, 'A' if current else 'V')
            pin = ('−', '+')[index] if item.comp_type in ('V', 'VAC') else index+1
            title = f'{item.name}({pin})'
            line = f'{key[0]} = {reading}'
            width = max(painter.fontMetrics().horizontalAdvance(s) for s in (title, line)) + 14
            side = -1 if origin.x() < item.scenePos().x() else 1
            for height in (44, 82, 120, 158):
                for dx, dy in ((side,-1),(-side,-1),(side,1),(-side,1)):
                    tip = origin + QPointF(dx*30, dy*height)
                    box = QRectF(tip.x() + (4 if dx > 0 else -width-4), tip.y()-16, width, 32)
                    if not any(box.intersects(other) for other in occupied):
                        break
                else:
                    continue
                break
            occupied.append(box)
            painter.setPen(QPen(color, 1.3))
            painter.setBrush(QColor(COLORS['panel']))
            painter.drawLine(origin, tip)
            axis = (tip-origin) / (tip-origin).manhattanLength()
            normal = QPointF(-axis.y(), axis.x())
            painter.drawPolygon(QPolygonF([tip, tip-axis*14+normal*7, tip-axis*14-normal*7]))
            if current:
                mid = (origin+tip)/2
                painter.drawEllipse(mid, 8, 8)
                painter.drawPolyline(QPolygonF([mid+QPointF(-5,0), mid+QPointF(5,0),
                                               mid+QPointF(1,-4), mid+QPointF(5,0), mid+QPointF(1,4)]))
            painter.setPen(QPen(QColor(COLORS['panel_brd']), .8))
            painter.drawRoundedRect(box, 4, 4)
            painter.setPen(color)
            painter.drawText(box.topLeft()+QPointF(7,12), title)
            painter.setPen(QColor(COLORS['text']))
            painter.drawText(box.topLeft()+QPointF(7,25), line)
    painter.restore()
