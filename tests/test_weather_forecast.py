"""Unit tests for weather forecast processor."""

import unittest

from weather.forecast import summarize_forecast_window


class TestWeatherForecast(unittest.TestCase):
    def test_spray_safe_window(self) -> None:
        summary = summarize_forecast_window(
            [
                {"temp_c": 28.0, "rain_mm": 0.0, "wind_kmh": 10.0},
                {"temp_c": 30.0, "rain_mm": 1.0, "wind_kmh": 12.0},
            ]
        )
        self.assertTrue(summary["spray_safe"])
        self.assertEqual(summary["avg_temp_c"], 29.0)


if __name__ == "__main__":
    unittest.main()
