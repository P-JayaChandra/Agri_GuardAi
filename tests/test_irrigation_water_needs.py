"""Unit tests for irrigation water requirement estimation."""

import unittest

from irrigation.water_needs import estimate_irrigation_need


class TestIrrigationWaterNeeds(unittest.TestCase):
    def test_net_irrigation_and_liters(self) -> None:
        res = estimate_irrigation_need(et0_mm_day=5.0, crop_coefficient_kc=1.2, effective_rain_mm=1.0, area_hectares=2.0)
        self.assertEqual(res["net_irrigation_mm"], 5.0)
        self.assertEqual(res["volume_liters"], 100000.0)

    def test_rain_exceeds_etc_returns_zero(self) -> None:
        res = estimate_irrigation_need(et0_mm_day=4.0, crop_coefficient_kc=1.0, effective_rain_mm=10.0)
        self.assertEqual(res["net_irrigation_mm"], 0.0)


if __name__ == "__main__":
    unittest.main()
