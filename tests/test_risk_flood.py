"""Unit tests for flood risk prediction."""

import unittest

from risk.flood import predict_flood_risk


class TestFloodRisk(unittest.TestCase):
    def test_high_flood_risk(self) -> None:
        res = predict_flood_risk(rainfall_mm_24h=140.0, drainage_capacity_mm_24h=60.0, soil_saturation_pct=95.0)
        self.assertEqual(res["level"], "high")

    def test_low_flood_risk(self) -> None:
        res = predict_flood_risk(rainfall_mm_24h=20.0, drainage_capacity_mm_24h=60.0, soil_saturation_pct=50.0)
        self.assertEqual(res["level"], "low")


if __name__ == "__main__":
    unittest.main()
