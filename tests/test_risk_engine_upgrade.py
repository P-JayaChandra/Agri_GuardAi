"""Regression and upgrade tests for RiskEngine."""

import unittest

from risk_engine import RiskEngine


class TestRiskEngineUpgrade(unittest.TestCase):
    def test_compare_historical_risk(self) -> None:
        res = RiskEngine.compare_historical_risk(75, [50, 60, 65])
        self.assertEqual(res["delta"], 10)
        self.assertEqual(res["trend"], "worsening")

    def test_predict_short_term_risk(self) -> None:
        proj = RiskEngine.predict_short_term_risk(60, forecast_rain_mm=65.0, forecast_temp_c=39.0)
        self.assertEqual(proj["projected_score_48h"], 75)
        self.assertEqual(proj["delta"], 15)


if __name__ == "__main__":
    unittest.main()
