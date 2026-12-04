"""Unit tests for VPD calculator."""

import unittest

from weather.vpd import calculate_vpd_kpa


class TestWeatherVPD(unittest.TestCase):
    def test_vpd_optimal_and_fungal_risk(self) -> None:
        self.assertEqual(calculate_vpd_kpa(25.0, 70.0)["status"], "optimal")
        self.assertEqual(calculate_vpd_kpa(22.0, 95.0)["status"], "high_fungal_risk")


if __name__ == "__main__":
    unittest.main()
