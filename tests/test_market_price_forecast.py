"""Unit tests for market price forecasting."""

import unittest

from market.price_forecast import forecast_short_term_price


class TestPriceForecast(unittest.TestCase):
    def test_rising_trend_forecast(self) -> None:
        res = forecast_short_term_price([2000.0, 2100.0, 2200.0], window=3)
        self.assertEqual(res["forecast_price"], 2100.0)
        self.assertEqual(res["trend"], "rising")


if __name__ == "__main__":
    unittest.main()
