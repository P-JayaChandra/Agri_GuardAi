"""Unit tests for drought risk prediction."""

import unittest

from risk.drought import predict_drought_risk


class TestDroughtRisk(unittest.TestCase):
    def test_high_drought_risk(self) -> None:
        res = predict_drought_risk(rainfall_mm_30d=10.0, normal_rainfall_mm_30d=100.0, soil_moisture_pct=12.0)
        self.assertEqual(res["level"], "high")
        self.assertGreaterEqual(res["drought_score"], 65.0)

    def test_low_drought_risk(self) -> None:
        res = predict_drought_risk(rainfall_mm_30d=95.0, normal_rainfall_mm_30d=100.0, soil_moisture_pct=35.0)
        self.assertEqual(res["level"], "low")


if __name__ == "__main__":
    unittest.main()
