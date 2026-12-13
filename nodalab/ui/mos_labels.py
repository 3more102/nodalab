"""Display-only terminal guides for SG13G2 cells created by the MOS generator."""
from math import hypot
from typing import NamedTuple
from PyQt6.QtCore import QCoreApplication, QPointF, QRectF, Qt
from PyQt6.QtGui import QColor, QPainter, QPolygonF, QTransform
from nodalab.engine.native_eda_jobs import mask_job


def instance_transforms(shape):
    xy = shape['xy']
    cols, rows = shape['cols'], shape['rows']
    origin = QPointF(*xy[0])
    dx = dy = QPointF()
    if len(xy) == 3:
        dx = (QPointF(*xy[1]) - origin) / cols
        dy = (QPointF(*xy[2]) - origin) / rows
    for i in range(cols):
        for j in range(rows):
            p = origin + i * dx + j * dy
            scale = shape['scale']
            yield (QTransform().translate(p.x(), p.y()).rotate(shape['angle'])
                   .scale(scale, -scale if shape['mirror'] else scale))


def legacy_psd(shapes):
    """Return corrected shapes only for an exact legacy generator match."""
    if len(shapes) < 3 or shapes[1].get('layer') != [14, 0] or shapes[2].get('layer') != [31, 0]:
        return None
    points = shapes[1]['xy']
    if len(points) != 5 or points[0] != [-200, -200]:
        return None
    fixed = shapes.copy()
    fixed[1] = dict(shapes[1], xy=[[x, y + (-100 if y == -200 else 100)] for x, y in points])
    return fixed if contacts(fixed) else None


def contacts(shapes):
    # Verify the actual drawing, including older cells named simply N or P.
    if not shapes or shapes[0].get('layer') != [1, 0] or len(shapes[0]['xy']) != 5:
        return []
    metal = [s['xy'] for s in shapes if s.get('layer') == [8, 0]]
    if not 4 <= len(metal) <= 35 or any(len(p) != 5 for p in metal):
        return []
    w = shapes[0]['xy'][2][1]
    length = metal[2][0][0] - metal[1][0][0] - 600
    try:
        expected = mask_job('mos', pmos=any(s.get('layer') == [31, 0] for s in shapes),
                            w=w, l=length, n=len(metal)-3, origin=[0, 0])
    except ValueError:
        return []
    if len(expected) != len(shapes) or any(
            s.get('layer') != e['layer'] or s['xy'] != e['xy']
            for s, e in zip(shapes, expected)):
        return []
    labels = ['B'] + ['SD'[i % 2] for i in range(len(metal)-2)] + ['G']
    return [(label, QPolygonF([QPointF(*p) for p in xy[:4]]))
            for label, xy in zip(labels, metal)]


class Guide(NamedTuple):
    owner: int | None
    label: str
    center: QPointF
    metal: QPolygonF


def terminal_guides(cells, top):
    local = {}
    def visit(name, transform, owner):
        shapes = cells[name]['shapes']
        if name not in local:
            local[name] = contacts(legacy_psd(shapes) or shapes)
        for label, polygon in local[name]:
            metal = transform.map(polygon)
            yield Guide(owner, label, (metal[0] + metal[2]) / 2, metal)
        for index, shape in enumerate(shapes):
            if 'ref' in shape:
                for instance in instance_transforms(shape):
                    yield from visit(shape['ref'], instance * transform, index if owner is None else owner)
    return list(visit(top, QTransform(), None))


SIZE = 15
NAMES = {'G': 'Gate', 'D': 'Drain', 'S': 'Source', 'B': 'Body'}


def visible_guides(canvas, *, with_owner=False):
    """Use the projected Metal1 width, including instance magnification and rotation."""
    if not canvas.guides or '8 / 0' in canvas.editor.hidden or not canvas.editor.show_pins.isChecked():
        return
    view = canvas.viewportTransform()
    offset = QPointF()
    if canvas.drag_origin:
        offset = QPointF(canvas.cursor_xy[0]-canvas.drag_origin[0], canvas.cursor_xy[1]-canvas.drag_origin[1])
    visible = QRectF(canvas.viewport().rect())
    occupied = set()
    for guide in canvas.guides:
        delta = offset if guide.owner == canvas.selected else QPointF()
        poly = QPolygonF([view.map(QPointF(p.x()+delta.x(), -p.y()-delta.y())) for p in guide.metal])
        if not visible.intersects(poly.boundingRect()):
            continue
        # Keep labels outside the end of the strip, away from the contact cuts.
        axis = poly[3] - poly[0]
        width = poly[1] - poly[0]
        height = hypot(axis.x(), axis.y())
        if min(height, hypot(width.x(), width.y())) <= SIZE + 2:
            continue
        normal = axis / height
        if guide.label != 'G':
            normal = -normal
        clearance = 3 + SIZE / 2 * (abs(normal.x()) + abs(normal.y()))
        center = (poly[0]+poly[2]) / 2 + normal * (height / 2 + clearance)
        rect = QRectF(0, 0, SIZE, SIZE)
        rect.moveCenter(center)
        if not visible.contains(rect):
            continue
        keys = {(int(x//SIZE), int(y//SIZE)) for x in (rect.left(), rect.right())
                for y in (rect.top(), rect.bottom())}
        if not occupied.isdisjoint(keys):
            continue
        occupied.update(keys)
        yield (guide if with_owner else guide.label), rect, poly


def guide_tooltip(canvas, pos):
    pos = QPointF(pos)
    for label, rect, metal in visible_guides(canvas):
        if rect.contains(pos) or metal.containsPoint(pos, Qt.FillRule.WindingFill):
            name = QCoreApplication.translate('MosGuide', NAMES[label])
            return f'{label} · {name}'
    return ''


def draw_guides(canvas, painter):
    if not canvas.guides:
        return
    painter.save()
    painter.resetTransform()
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    font = painter.font()
    font.setPixelSize(11)
    font.setBold(True)
    painter.setFont(font)
    for label, rect, _ in visible_guides(canvas):
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(8, 19, 33, 170))
        painter.drawRoundedRect(rect, 3, 3)
        painter.setPen(QColor('#ffffff'))
        painter.drawText(rect, Qt.AlignmentFlag.AlignCenter, label)
    painter.restore()
