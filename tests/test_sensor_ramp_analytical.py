from math import exp, isclose
import unittest

from nodalab.resistive_sensors import SensorDrive, dynamics

class RampAnalytical(unittest.TestCase):
    def make(self,**kwargs):
        options = dict(mode='ramp', target=5, delay=1, duration=2, tau=1, lag=True)
        options.update(kwargs)
        return SensorDrive('FSR', 1, {}, dynamics('FSR', options))

    def test_closed_form_inside_rising_ramp(self):
        drive = self.make()
        self.assertAlmostEqual(drive.advance(1,0,2,1), 1+2/exp(1), places=13)

    def test_one_step_crosses_both_corners(self):
        drive = self.make()
        expected = 5-2*(1-exp(-2))*exp(-1)
        self.assertAlmostEqual(drive.advance(1,0,4,4), expected, places=13)

    def test_descending_ramp_subdivision_invariant(self):
        drive = self.make(target=0)
        single=drive.advance(1,0,4,4)
        multiple=1
        for i in range(1,161):
            multiple=drive.advance(multiple,0,i/40,1/40)
        self.assertAlmostEqual(single, multiple, places=12)
        self.assertAlmostEqual(single, .5*(1-exp(-2))*exp(-1), places=13)

    def test_small_step_ramp_forcing_does_not_cancel(self):
        drive = self.make(delay=0, duration=1, tau=1e6)
        # For target x(t)=1+4t and y(0)=1, exact rise scales as 2 t²/tau.
        actual=drive.advance(1,0,.001,.001)-1
        self.assertTrue(isclose(actual,2e-12,rel_tol=.0002),actual)

    def test_constant_power_and_ramp_superpose(self):
        kwargs=dict(mode='ramp',target=35,delay=1,duration=2,theta=100,tau=1,lag=True,heating=True)
        drive=SensorDrive('PTC',25,{},dynamics('PTC',kwargs))
        expected=35-5*(1-exp(-2))*exp(-1)+4*(1-exp(-4))
        self.assertAlmostEqual(drive.advance(25,.04,4,4),expected,places=13)

    def test_manual_and_step_controls_unchanged(self):
        self.assertAlmostEqual(self.make(manual=True).advance(1,0,4,4),1)
        self.assertAlmostEqual(self.make(mode='step').advance(1,0,3,3),5-4*exp(-2))
