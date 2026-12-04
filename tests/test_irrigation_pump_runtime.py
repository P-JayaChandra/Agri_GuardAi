"""Unit tests for irrigation pump runtime calculator."""

import unittest

from irrigation.pump_runtime import calculate_pump_runtime_hours


class TestPumpRuntime(unittest.TestCase):
    def test_pump_runtime_hours(self) -> None:
        self.assertEqual(calculate_pump_runtime_hours(12000.0, 4000.0), 3.0)


if __name__ == "__main__":
    unittest.main()
