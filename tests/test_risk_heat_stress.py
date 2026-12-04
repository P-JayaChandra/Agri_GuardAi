"""Unit tests for crop heat stress risk prediction."""

import unittest

from risk.heat_stress import predict_heat_stress_risk


class TestHeatStressRisk(unittest.TestCase):
    def test_high_heat_stress(self) -> None:
        res = predict_heat_stress_risk(max_temp_c=43.0, consecutive_hot_days=6)
        self.assertEqual(res["level"], "high")

    def test_low_heat_stress(self) -> None:
        res = predict_heat_stress_risk(max_temp_c=31.0, consecutive_hot_days=0)
        self.assertEqual(res["level"], "low")


if __name__ == "__main__":
    unittest.main()
