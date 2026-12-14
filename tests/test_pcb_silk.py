import json
import os
from io import BytesIO
from zipfile import ZipFile

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
import pytest
from PyQt6.QtGui import QColor, QImage
from PyQt6.QtWidgets import QApplication, QFileDialog

from nodalab.pcb import PcbBoard
from nodalab.pcb_fabrication import manufacturing_archive
from nodalab.pcb_silk import SilkImage, ink_mask, rectangles
from nodalab.ui.pcb_editor import PcbEditorWidget
from nodalab.ui.pcb_silk_dialog import SilkDialog

APP = QApplication.instance() or QApplication([])


def pattern():
    image = QImage(4, 2, QImage.Format.Format_RGBA8888)
    image.fill(QColor('white'))
    for y in range(2):
        image.setPixelColor(0, y, QColor('black'))
        image.setPixelColor(3, y, QColor('transparent'))
    return image


def test_ink_and_alpha():
    assert rectangles(ink_mask(pattern(), 4, 1, 128, False)) == ((0, 0, 1, 2),)
    assert rectangles(ink_mask(pattern(), 4, 1, 128, True)) == ((1, 0, 2, 2),)
    with pytest.raises(ValueError):
        ink_mask(pattern(), 100, .01, 128, False)


def test_import_edit_and_reopen(tmp_path, monkeypatch):
    path = str(tmp_path / 'logo.png')
    assert pattern().save(path)
    monkeypatch.setattr(QFileDialog, 'getOpenFileName', lambda *args: (path, ''))

    def choose(dialog):
        dialog.width_field.setValue(4)
        dialog.pitch.setValue(1)
        dialog.threshold.setValue(0)
        assert dialog.ink is None
        dialog.threshold.setValue(128)
        assert dialog.artwork().rectangles == ((0, 0, 1, 2),)
        return 1

    monkeypatch.setattr(SilkDialog, 'exec', choose)
    editor = PcbEditorWidget(board=PcbBoard(outline=(10, 10, 20, 20)))
    assert editor.import_silkscreen_image()
    os.unlink(path)
    image, = editor.board.silk_images
    assert image.x_mm == image.y_mm == 20
    assert editor.apply_properties(image, {'width_mm': 8., 'angle': 90., 'layer': 'B.SilkS'})
    assert image.height_mm == 4
    assert image.placed_path().boundingRect().getRect() == pytest.approx((18, 22, 4, 2))
    with pytest.raises(ValueError):
        editor.apply_properties(image, {'layer': 'F.Cu'})
    data = json.loads(json.dumps(editor.board.to_dict()))
    assert PcbBoard.from_dict(data).silk_images == [image]
    assert editor.delete_selected() and not editor.board.silk_images
    assert editor.undo() and editor.board.silk_images == [image]
    assert editor.redo() and not editor.board.silk_images
    editor.close()


@pytest.mark.parametrize('layer,x', [('F.SilkS', 8), ('B.SilkS', 11)])
def test_gerber_has_mirrored_ink_only_on_requested_side(layer, x):
    board = PcbBoard(outline=(10, 10, 20, 20))
    empty = ZipFile(BytesIO(manufacturing_archive(board)))
    board.silk_images.append(SilkImage(20, 20, 4, layer, 4, 2, ((0, 0, 1, 2),)))
    with ZipFile(BytesIO(manufacturing_archive(board))) as archive:
        name = layer + '.gbr'
        for other in archive.namelist():
            if other != name:
                assert archive.read(other) == empty.read(other)
        data = archive.read(name).decode()
        assert data.count('G36*') == 1
        for xx in (x, x+1):
            for yy in (9, 11):
                assert f'X{xx}000000Y{yy}000000' in data
    board.silk_images[0].x_mm = 0
    with pytest.raises(ValueError, match='silkscreen'):
        manufacturing_archive(board)
