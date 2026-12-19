"""AC power supplied by independent sources balances passive load power."""
import math

import pytest

from nodalab.engine import Capacitor, CurrentSource, Inductor, MNASolver, Resistor
from nodalab.engine import VoltageSource, VoltageSourceAC


@pytest.mark.parametrize('kind', ['capacitive', 'inductive'])
def test_pure_reactive_load_reports_the_load_sign(kind):
    frequency, voltage = 50, 5
    omega = math.tau * frequency
    source = VoltageSourceAC('V1', 'n', '0', voltage, frequency)
    if kind == 'capacitive':
        part = Capacitor('X', 'n', '0', 10e-6)
        expected = -voltage**2 * omega * part.C
    else:
        part = Inductor('X', 'n', '0', 0.1)
        expected = voltage**2 / (omega * part.L)
    result = MNASolver().solve_ac_single([source, part], frequency)
    assert result['success'], result.get('error')
    assert result['powers']['X']['Q'] == pytest.approx(expected)
    assert result['powers']['V1']['Q'] == pytest.approx(-expected)
    assert result['total']['P'] == pytest.approx(0, abs=1e-12)
    assert result['total']['Q'] == pytest.approx(expected)
    assert result['total']['fp_type'] == kind


def test_all_independent_ac_sources_contribute_to_total():
    sources = [VoltageSourceAC('VS', 'nv', '0', 5, 60),
               VoltageSource('VA', 'na', '0', 0, ac_voltage=4),
               CurrentSource('IS', '0', 'ni', 0, ac_current=0.01)]
    loads = [Resistor('RV', 'nv', '0', 100), Resistor('RA', 'na', '0', 200),
             Resistor('RI', 'ni', '0', 300)]
    result = MNASolver().solve_ac_single(sources + loads, 60)
    assert result['success'], result.get('error')
    expected = 5**2 / 100 + 4**2 / 200 + .01**2 * 300
    assert result['total']['P'] == pytest.approx(expected)
    assert result['powers']['IS']['P'] == pytest.approx(-.01**2 * 300)
    assert sum(p['P'] for p in result['powers'].values()) == pytest.approx(0)
    assert result['total']['fp_type'] == 'unity'
