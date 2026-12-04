"""Unit tests for historical risk analytics."""

import unittest

from risk.history import analyze_risk_trend


class TestRiskHistory(unittest.TestCase):
    def test_worsening_and_improving_trends(self) -> None:
        self.assertEqual(analyze_risk_trend([20.0, 40.0, 60.0])["trend"], "worsening")
        self.assertEqual(analyze_risk_trend([70.0, 50.0, 30.0])["trend"], "improving")


if __name__ == "__main__":
    unittest.main()
