"""Unit tests for rainwater harvesting estimator."""

import unittest

from irrigation.rain_harvest import estimate_harvested_rainwater_liters


class TestRainHarvest(unittest.TestCase):
    def test_estimate_harvested_liters(self) -> None:
        liters = estimate_harvested_rainwater_liters(catchment_area_m2=100.0, rainfall_mm=25.0, runoff_coefficient=0.8)
        self.assertEqual(liters, 2000.0)


if __name__ == "__main__":
    unittest.main()
