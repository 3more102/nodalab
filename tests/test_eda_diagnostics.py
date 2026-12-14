import os
import re
from pathlib import Path

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
from PyQt6.QtWidgets import QApplication

from nodalab.ui.dialogs.eda_jobs_dialog import EdaJobDialog, EdaWorker
from nodalab.ui.eda_diagnostics import drc_details, severity

APP = QApplication.instance() or QApplication([])


def test_log_severity():
    for line in ['Rule NW.a: 0 error(s)', '0 warnings', 'No errors', 'Errors: 0',
                 'missing ports are treated as errors.', 'IGNORE_TOP_PORTS_MISMATCH']:
        assert severity(line) is None
    for line in ['WARNING: foo', '%Warning-WIDTH: foo', 'Advertencia: foo', '3 warnings']:
        assert severity(line) == 'warning'
    for line in ['file.sv:10: error: foo', 'Rule NW.a: 2 error(s)', 'FATAL: foo']:
        assert severity(line) == 'error'


def test_verification_dialog(tmp_path, monkeypatch):
    monkeypatch.setattr(EdaWorker, 'start', lambda self: None)
    markers = tmp_path / 'density.lyrdb'
    markers.write_text("""<report-database>
        <categories><category><name>M1.j</name>
        <description>Min. global Metal1 density [%]: 35.00.</description>
        </category></categories>
        <items><item><cell>INV</cell><category>'M1.j'</category><values>
        <value>text: 'ratio_percent : 21.122'</value>
        <value>text: 'limit_percent : 35.000 (min)'</value>
        </values></item></items></report-database>""")
    report = dict(timed_out=False, status=0, stdout='Rule NW.a: 0 error(s)', stderr='')
    warning = '[12:30:00] WARNING  Extraction\n                    ignores wells'
    result = dict(folder=str(tmp_path), pdk='IHP', revision='v1', klayout='KLayout',
                  drc=[dict(deck='density', status='violations', violations=1,
                            markers=str(markers), report=report)],
                  lvs=dict(status='match', report=report),
                  pex=dict(kpex='kpex', netlist='extracted', resistor_cards=2, capacitor_cards=1,
                           status='extracted', report=dict(report, stdout=warning)))
    dialog = EdaJobDialog(None, None, 'asic', None)
    dialog._finished(result, '')
    log = dialog.log
    assert len(log.locations['error']) == len(log.locations['warning']) == 1
    assert '21.122%' in log.toPlainText() and 'min 35.000%' in log.toPlainText()
    assert warning in log.toPlainText()
    log.buttons['warning'][0].click()
    assert 'WARNING' in log.textCursor().block().text()
    log.buttons['error'][0].click()
    assert 'INV · M1.j' in log.textCursor().block().text()
    marks = log.extraSelections()
    assert marks[1].format.background() != marks[-1].format.background()
    assert marks[-2].format.background() == marks[-1].format.background()
    markers.write_text('<broken>')
    assert drc_details(markers) == []
    dialog._finished(None, 'Tool missing')
    assert log.locations == {'error': [0], 'warning': []}
    dialog.close()


def test_no_emoji_in_application_sources():
    root = Path(__file__).resolve().parents[1]
    forbidden = re.compile(r'[\U0001F000-\U0001FAFF\uFE0F\u2705\u274C\u2713\u2717\u26A0]')
    sources = [root / 'main.py', *(root / 'nodalab').rglob('*.py'),
               *(root / 'nodalab/translations').glob('*.ts'), *(root / 'native').glob('*.rs'),
               *(root / 'native').glob('*/*.rs')]
    assert not [p for p in sources if forbidden.search(p.read_text(encoding='utf-8'))]
