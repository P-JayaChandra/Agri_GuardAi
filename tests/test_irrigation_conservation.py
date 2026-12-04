"""Unit tests for water conservation analytics."""

import unittest

from irrigation.conservation import calculate_water_savings


class TestWaterConservation(unittest.TestCase):
    def test_drip_saves_water_over_flood(self) -> None:
        res = calculate_water_savings(flood_liters=10000.0)
        self.assertLess(res["drip_liters"], 10000.0)
        self.assertGreater(res["saved_pct"], 30.0)


if __name__ == "__main__":
    unittest.main()
