"""Monochrome PCB artwork stored as integer rectangles on a regular grid."""
from dataclasses import dataclass
import math

import numpy as np
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QImage, QPainterPath, QTransform

SILK_LAYERS = ('F.SilkS', 'B.SilkS')
MAX_CELLS = 1024


@dataclass
class SilkImage:
    x_mm: float
    y_mm: float
    width_mm: float
    layer: str
    columns: int
    rows: int
    rectangles: tuple
    angle: float = 0.

    def __post_init__(self):
        if (self.layer not in SILK_LAYERS or not 0 < self.width_mm <= 10000
                or not all(map(math.isfinite, (self.x_mm, self.y_mm, self.angle)))
                or not all(type(n) is int and 1 <= n <= MAX_CELLS for n in (self.columns, self.rows))
                or not 1 <= len(self.rectangles) <= self.columns * self.rows):
            raise ValueError('Invalid silkscreen image')
        for rect in self.rectangles:
            x, y, w, h = rect
            if not (all(type(v) is int for v in rect) and 0 <= x < x+w <= self.columns
                    and 0 <= y < y+h <= self.rows):
                raise ValueError('Invalid silkscreen rectangle')

    @property
    def height_mm(self):
        return self.width_mm * self.rows / self.columns

    def path(self):
        pitch = self.width_mm / self.columns
        shape = QPainterPath()
        shape.setFillRule(Qt.FillRule.WindingFill)
        for x, y, w, h in self.rectangles:
            shape.addRect((x-self.columns/2)*pitch, (y-self.rows/2)*pitch, w*pitch, h*pitch)
        return shape

    def transform(self):
        placement = QTransform().translate(self.x_mm, self.y_mm).rotate(self.angle)
        if self.layer == 'B.SilkS':
            placement.scale(-1, 1)
        return placement

    def placed_path(self):
        return self.transform().map(self.path())


def ink_mask(image, width_mm, pitch, threshold, invert):
    """Average source pixels before thresholding. Alpha always masks the ink."""
    columns = max(1, int(width_mm / pitch + 1e-9))
    rows = max(1, round(columns * image.height() / image.width()))
    if max(columns, rows) > MAX_CELLS:
        raise ValueError('Increase cell size or reduce image width.')
    scaled = image.scaled(columns, rows, Qt.AspectRatioMode.IgnoreAspectRatio,
                          Qt.TransformationMode.SmoothTransformation)
    rgba = scaled.convertToFormat(QImage.Format.Format_RGBA8888)
    pixels = np.frombuffer(rgba.constBits().asstring(rgba.sizeInBytes()), dtype=np.uint8)
    pixels = pixels.reshape(rows, columns, 4)
    gray = pixels[:, :, :3] @ np.array([.299, .587, .114], dtype=np.float32)
    return (pixels[:, :, 3] >= 128) & ((gray < threshold) ^ invert)


def rectangles(mask):
    """Merge adjacent ink cells horizontally, then coalesce identical runs vertically."""
    changes = np.diff(mask.astype(np.int8), axis=1, prepend=0, append=0)
    result = []
    previous = {}
    for y, row in enumerate(changes):
        current = {}
        for x, end in np.flatnonzero(row).reshape(-1, 2).tolist():
            key = (x, end)
            if key in previous:
                index = previous[key]
                left, top, width, height = result[index]
                result[index] = left, top, width, height+1
            else:
                index = len(result)
                result.append((x, y, end-x, 1))
            current[key] = index
        previous = current
    return tuple(result)
