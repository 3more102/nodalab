import os
from pathlib import Path

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
from PyQt6.QtCore import QPoint, QPointF, Qt
from PyQt6.QtGui import QKeySequence
from PyQt6.QtTest import QTest
from PyQt6.QtWidgets import QApplication, QMessageBox
from main import MainWindow
from nodalab.engine.native_exchange import inspect_exchange, write_layout
from nodalab.ui.silicon import Change

APP = QApplication.instance() or QApplication([])


def test_gds_preserves_and_edits_hierarchy(tmp_path):
    cell = {'shapes': [{'layer': [8,0], 'xy': [[0,0],[20,0],[20,10],[0,0]]}]}
    parent = {'shapes': [{'ref':'PART', 'xy':[[100,200]]},
                         {'layer':[10,0], 'xy':[[0,0],[10,10]], 'width':5}]}
    raw = write_layout(b'', {'PART':cell, 'TOP':parent})
    design = inspect_exchange(raw, 'layout')
    assert design['top'] == ['TOP']
    assert design['dbu_m'] == 1e-9
    cells = {c['name']: c for c in design['cells']}
    for c in cells.values():
        for i,shape in enumerate(c['shapes']):
            shape['original'] = i
    assert write_layout(raw, cells) == raw
    cells['TOP']['shapes'][0]['xy'] = [[310,220]]
    cells['TOP']['shapes'][1].update(width=42, layer=[7,3])
    cells['PART']['shapes'].clear()
    changed = inspect_exchange(write_layout(raw,cells), 'layout')
    part, top = changed['cells']
    assert not part['shapes']
    assert top['shapes'][0]['xy'] == [[310,220]]
    assert top['shapes'][1]['layer'] == [7,3]
    assert top['shapes'][1]['width'] == 42


def test_layout_gestures_and_save(tmp_path, monkeypatch):
    w = MainWindow(launch=True)
    w.show()
    w.activateWindow()
    try:
        for key, kind in [('E','schematic'),('P','pcb'),('I','silicon')]:
            APP.processEvents()
            QTest.keySequence(APP.focusWidget() or w, QKeySequence('Ctrl+Shift+'+key))
            assert w._active_tab()['kind'] == kind
        s = w._silicon
        c = s.canvas
        view = c.viewport()
        s.modes.buttons()[1].click()
        QTest.mousePress(view,Qt.MouseButton.LeftButton,pos=QPoint(80,80))
        QTest.mouseRelease(view,Qt.MouseButton.LeftButton,pos=QPoint(230,170))
        assert not s.history.isClean()
        s.select_btn.click()
        QTest.mousePress(view,Qt.MouseButton.LeftButton,pos=QPoint(130,110))
        QTest.mouseRelease(view,Qt.MouseButton.LeftButton,pos=QPoint(160,110))
        assert s.history.index() == 2
        s.history.undo()
        s.history.redo()
        s.history.push(Change(s,'CHILD',None,[]))
        s.add({'layer':[8,0],'xy':[[0,0],[10,10]],'width':4,'cap':0})
        s.cells.setCurrentText('TOP')
        s.add(dict(ref='CHILD',xy=[[0,0]],scale=1,angle=0,mirror=False,rows=1,cols=1))
        s.file = tmp_path / 'layout.gds'
        assert w._save_circuit()
        assert s.history.isClean()
        s.load(s.file)
        assert len(s.library['TOP']['shapes']) == 2
        assert s.library['CHILD']['shapes'][0]['width'] == 4
        s.add({'layer':[8,0],'xy':[[0,0],[20,20]],'width':1,'cap':0})
        monkeypatch.setattr(QMessageBox,'question',lambda *a: QMessageBox.StandardButton.Cancel)
        w._close_sheet(w.tab_widget.currentIndex())
        assert w._is_silicon_tab()
        s.history.undo()
        w._close_sheet(w.tab_widget.currentIndex())
        assert w.tab_widget.count() == 2
    finally:
        if hasattr(w,'_silicon'):
            w._silicon.history.setClean()
        w.close()


def test_silicon_trackpad_pan_and_mouse_zoom():
    from PyQt6.QtCore import QPointF
    from PyQt6.QtGui import QWheelEvent
    from PyQt6.QtWidgets import QTabBar
    w = MainWindow(launch=True)
    w.show()
    try:
        w._start_route('schematic')
        w._open_silicon()
        APP.processEvents()
        canvas = w._silicon.canvas
        pos = QPoint(140, 120)

        def wheel(pixels, angle):
            event = QWheelEvent(QPointF(pos), QPointF(canvas.viewport().mapToGlobal(pos)),
                                pixels, angle, Qt.MouseButton.NoButton, Qt.KeyboardModifier.NoModifier,
                                Qt.ScrollPhase.NoScrollPhase, False)
            APP.sendEvent(canvas.viewport(), event)
            assert event.isAccepted()

        scale = canvas.transform().m11()
        origin = canvas.mapToScene(pos)
        wheel(QPoint(25, -40), QPoint(5, -10))
        assert canvas.transform().m11() == scale
        assert canvas.mapFromScene(origin) == pos + QPoint(25, -40)
        anchor = canvas.mapToScene(pos)
        wheel(QPoint(), QPoint(0, 120))
        assert canvas.transform().m11() > scale
        assert (canvas.mapFromScene(anchor) - pos).manhattanLength() <= 2
        tabs = w.tab_widget.tabBar()
        tabs.moveTab(1, 0)
        tabs.tabButton(0, QTabBar.ButtonPosition.RightSide).click()
        assert w.tab_widget.count() == 1
        assert w.scene is not None
    finally:
        w.close()


def test_mos_terminal_guides_rotate_and_reload(tmp_path):
    from PyQt6.QtWidgets import QToolButton
    w = MainWindow(launch=True)
    w.show()
    try:
        w._start_route('silicon')
        APP.processEvents()
        s = w._silicon
        s.place_mos(False, 1000, 130, 1, [0, 0])
        s.place_mos(True, 1005, 135, 1, [0, 4000])
        canvas = s.canvas
        canvas.fit()
        APP.processEvents()
        start = canvas.guides.copy()
        assert [guide.label for guide in start] == list('BSDGBSDG')
        from nodalab.ui.mos_labels import visible_guides, guide_tooltip
        initial = canvas.transform()
        canvas.resetTransform()
        canvas.scale(.08, .08)
        canvas.centerOn(0, -2800)
        labels = list(visible_guides(canvas))
        assert len(labels) == 8
        for label, rect, metal in labels:
            assert not rect.intersects(metal.boundingRect())
            assert guide_tooltip(canvas, rect.center().toPoint()).startswith(label + ' · ')
            assert guide_tooltip(canvas, metal.boundingRect().center()).startswith(label + ' · ')
        QTest.keyClick(canvas, Qt.Key.Key_L)
        assert not s.show_pins.isChecked() and not list(visible_guides(canvas))
        QTest.keyClick(canvas, Qt.Key.Key_L)
        assert s.show_pins.isChecked()
        canvas.scale(.4, .4)
        assert not list(visible_guides(canvas))
        canvas.setTransform(initial)
        canvas.fit()
        original = s.library[s.current]['shapes'][1]
        QTest.mouseClick(canvas.viewport(), Qt.MouseButton.LeftButton,
                         pos=canvas.mapFromScene(QPointF(200, -4500)))
        rotate = next(b for b in s.findChildren(QToolButton) if '90°' in b.toolTip())
        rotate.click()
        turned = canvas.guides.copy()
        assert turned[:4] == start[:4] and turned[4:] != start[4:]
        assert turned[5][2].x() == turned[6][2].x()
        assert turned[5][2].y() < turned[6][2].y()
        for _ in range(3):
            QTest.keyClick(canvas, Qt.Key.Key_R)
        assert canvas.guides == start
        assert list(s.library[s.current]['shapes'][1]['xy'][0]) == original['xy'][0]
        s.history.undo()
        assert s.library[s.current]['shapes'][1]['angle'] == 270
        s.history.redo()
        assert canvas.guides == start
        path = tmp_path/'inv.gds'
        for angle in (0, 90, 180, 270, 0):
            data = write_layout(s.original, s.library)
            assert not any('label' in shape for cell in inspect_exchange(data,'layout')['cells']
                           for shape in cell['shapes'])
            path.write_bytes(data)
            s.load(path)
            assert s.library[s.current]['shapes'][1]['angle'] == angle
            assert len(canvas.guides) == 8
            canvas.selected = 1
            s.modify('rotate')
    finally:
        w._silicon.history.setClean()
        w.close()


def test_inverter_mirror_align_and_shortcuts(tmp_path):
    w = MainWindow(launch=True)
    w.show()
    try:
        w._start_route('silicon')
        APP.processEvents()
        s = w._silicon
        s.place_mos(False, 500, 130, 1, [0, 0])
        s.place_mos(True, 1000, 130, 1, [400, 4000])
        c = s.canvas
        path = tmp_path/'inverter.gds'

        def reload():
            path.write_bytes(write_layout(s.original, s.library))
            s.load(path)
            c.fit()
            APP.processEvents()

        def click(g):
            pos = c.mapFromScene(QPointF(g.center.x(), -g.center.y()))
            QTest.mouseClick(c.viewport(), Qt.MouseButton.LeftButton, pos=pos)

        reload()
        start = c.guides.copy()
        click(start[-1])
        for key, angle in [(Qt.Key.Key_Plus, 270), (Qt.Key.Key_Minus, 0)]:
            QTest.keyClick(c, key, Qt.KeyboardModifier.ControlModifier)
            assert s.library[s.current]['shapes'][1]['angle'] == angle
        assert c.guides == start
        QTest.keyClick(c, Qt.Key.Key_Y)
        assert c.guides[-1].center.y() < c.guides[-2].center.y()
        reflected = c.guides.copy()
        reload()
        assert c.guides == reflected
        click(c.guides[-1])
        QTest.keyClick(c, Qt.Key.Key_Y)
        reload()
        assert c.guides == start
        click(c.guides[-1])
        QTest.keyClick(c, Qt.Key.Key_R)
        QTest.keyClick(c, Qt.Key.Key_R)
        gate = c.guides[-1].center
        QTest.keyClick(c, Qt.Key.Key_X)
        assert c.guides[-1].center == gate
        assert c.guides[5].center.x() < c.guides[6].center.x()
        mirrored = c.guides.copy()
        QTest.keyClick(c, Qt.Key.Key_A)
        click(c.guides[-1])
        click(c.guides[3])
        assert c.guides[3].center.x() == c.guides[-1].center.x()
        assert c.guides[:4] == start[:4]
        s.history.undo()
        assert c.guides == mirrored
        s.history.redo()
        aligned = c.guides.copy()
        reload()
        assert c.guides == aligned
        c.resetTransform()
        c.scale(.08, .08)
        c.centerOn(0, -2500)
        gate = c.guides[-1].center
        pos = c.mapFromScene(QPointF(gate.x(), -gate.y()))
        QTest.mousePress(c.viewport(), Qt.MouseButton.LeftButton, pos=pos)
        end = pos + QPoint(4, 20)
        QTest.mouseMove(c.viewport(), end)
        assert c.magnet
        QTest.mouseRelease(c.viewport(), Qt.MouseButton.LeftButton, pos=end)
        assert c.guides[-1].center.x() == gate.x()
        assert c.guides[-1].center.y() != gate.y()
    finally:
        w._silicon.history.setClean()
        w.close()


def test_independent_cmos_reference(tmp_path, monkeypatch):
    # This checks the generated CDL and GDS files. No external LVS process runs.
    monkeypatch.setattr('nodalab.engine.native_eda_jobs._tool', lambda name, project, home: name)
    from nodalab.ui.lvs_reference import inverter_reference
    from nodalab.engine.native_eda_jobs import active_project
    w = MainWindow(launch=True)
    try:
        w._start_route('silicon')
        s = w._silicon
        s.place_mos(False, 500, 130, 1, [0, 0])
        assert not inverter_reference(s.library, s.current)
        s.place_mos(True, 1000, 130, 1, [0, 4000])
        ref = inverter_reference(s.library, s.current)
        assert 'out in vss vss sg13_lv_nmos m=1 w=500n' in ref
        assert 'out in vdd vdd sg13_lv_pmos m=1 w=1000n' in ref
        data = write_layout(s.original, s.library)
        project, folder = active_project(tmp_path, data, s.current, 'lvs', reference_text=ref)
        assert Path(project['schematic']).read_text() == ref
        assert Path(project['layout']).read_bytes() == data
    finally:
        w._silicon.history.setClean()
        w.close()


def test_material_grid_and_single_expansion(tmp_path, monkeypatch):
    window = MainWindow(launch=True)
    window._start_route('schematic')
    window._open_silicon()
    editor = window._silicon
    try:
        editor.preset(editor.presets.findText('· Ge ', Qt.MatchFlag.MatchContains))
        assert editor.current_layer() == [201, 100]
        editor.grid.setValue(1)
        editor.width_box.setValue(3)
        editor.canvas.zoom_to_grid()
        assert editor.canvas.pitch == 1 and editor.track_width() == 3
        assert editor.canvas.transform().m11() == 16
        calls = []
        prepare = editor.prepare
        def count(*args):
            calls.append(1)
            return prepare(*args)
        monkeypatch.setattr(editor, 'prepare', count)
        editor.add(dict(layer=editor.current_layer(), xy=[[0, 0], [7, 0]], width=3, cap=0))
        assert len(calls) == 1
        editor.file = tmp_path / 'ge.gds'
        assert editor.save()
        editor.load(editor.file)
        assert editor.library['TOP']['shapes'][0]['width'] == 3
        assert 'Ge' in editor.layers.item(0).text()
        editor.pick_layer(editor.layers.item(0))
        assert editor.current_layer() == [201, 100]
        editor.set_units(.005)
        editor.grid.setValue(7)
        assert editor.grid.value() == 5 and editor.canvas.pitch == 1
    finally:
        editor.history.setClean()
        window.close()
