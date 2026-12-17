import unittest

from nodalab_rp2040_backend.micropython_api import MicroPythonApi
from nodalab_rp2040_backend.runtime import Rp2040Runtime


PERIOD = 1 << 30


class MicroPythonTicksTest(unittest.TestCase):
    def setUp(self):
        self.api = MicroPythonApi(Rp2040Runtime())
        self.time = self.api.import_module("time")

    def test_microsecond_counter_wraps_without_resetting_simulation_clock(self):
        self.assertIs(self.time, self.api.import_module("utime"))
        self.api.time_us = PERIOD - 2
        before = self.time.ticks_us()
        self.assertEqual(before, PERIOD - 2)
        self.api.time_us += 5
        self.assertEqual(self.time.ticks_us(), 3)
        self.assertEqual(self.time.ticks_cpu(), 3)
        self.assertEqual(self.time.ticks_diff(3, before), 5)
        self.assertEqual(self.time.ticks_diff(before, 3), -5)
        self.assertEqual(self.api.time_us, PERIOD + 3)
        events = []
        self.api.runtime.add_listener(events.append)
        pin_type = self.api.import_module("machine").Pin
        pin_type(0, pin_type.OUT).on()
        self.assertEqual(events[-1]["time_us"], PERIOD + 3)

    def test_milliseconds_wrap_in_milliseconds_not_microseconds(self):
        self.api.time_us = PERIOD * 1_000 - 1
        self.assertEqual(self.time.ticks_ms(), PERIOD - 1)
        self.api.time_us += 1
        self.assertEqual(self.time.ticks_ms(), 0)

    def test_wrap_deadlines_and_half_period_limits(self):
        self.assertEqual(self.time.ticks_add(0, -1), PERIOD - 1)
        self.assertEqual(self.time.ticks_add(PERIOD - 1, 2), 1)
        self.assertEqual(self.time.ticks_add(12, 4), 16)
        self.assertEqual(self.time.ticks_diff(16, 12), 4)
        self.assertEqual(self.time.ticks_diff(PERIOD // 2, 0), -(PERIOD // 2))
        for delta in (PERIOD // 2, -(PERIOD // 2)):
            with self.subTest(delta=delta), self.assertRaises(OverflowError):
                self.time.ticks_add(0, delta)
