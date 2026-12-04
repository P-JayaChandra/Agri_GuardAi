"""Unit tests for outbreak early-warning forecaster."""

import unittest

from risk.outbreak import forecast_outbreak_risk


class TestOutbreakForecaster(unittest.TestCase):
    def test_early_warning_triggered(self) -> None:
        res = forecast_outbreak_risk(nearby_infected_fields=4, humidity_pct=82.0, wind_kmh=25.0)
        self.assertTrue(res["early_warning"])
        self.assertGreaterEqual(res["outbreak_score"], 70.0)


if __name__ == "__main__":
    unittest.main()
