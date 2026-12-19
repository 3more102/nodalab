"""Analytic checks for exact frequency identity in the AC LU cache."""

import numpy as np

from nodalab.engine import Capacitor, MNASolver, Resistor, VoltageSourceAC


def _rc_case():
    # A deliberately scaled time constant puts the pole inside the formerly
    # rounded zero-omega bucket; MNA has no lower bound on positive frequency.
    r, c = 1e3, 1e8
    circuit = [VoltageSourceAC('VIN', 'in', '0', 1, 1000),
               Resistor('R', 'in', 'out', r),
               Capacitor('C', 'out', '0', c)]
    return circuit, r * c


def test_low_frequency_ac_sweep_matches_independent_rc_phasors():
    circuit, tau = _rc_case()
    result = MNASolver().solve_ac(circuit, 1e-12, 7e-12, 4, 'linear')
    assert result['success'], result['error']
    expected = 1 / (1 + 2j * np.pi * result['frequencies'] * tau)
    np.testing.assert_allclose(result['voltages']['out'], expected,
                               rtol=1e-12, atol=0)


def test_single_frequency_cache_does_not_depend_on_first_solved_frequency():
    circuit, tau = _rc_case()
    solver = MNASolver()
    for frequency in (7e-12, 1e-12, 7e-12):
        result = solver.solve_ac_single(circuit, frequency)
        assert result['success'], result['error']
        expected = 1 / (1 + 2j * np.pi * frequency * tau)
        np.testing.assert_allclose(result['voltages']['out'], expected,
                                   rtol=1e-12, atol=0)
