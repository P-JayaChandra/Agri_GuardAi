"""Unit tests for extreme weather alerts."""

import unittest

from weather.alerts import evaluate_extreme_weather_alerts


class TestWeatherAlerts(unittest.TestCase):
    def test_multiple_extreme_alerts(self) -> None:
        alerts = evaluate_extreme_weather_alerts(temp_c=43.0, wind_kmh=60.0, rainfall_mm_24h=10.0)
        types = [a["type"] for a in alerts]
        self.assertEqual(types, ["heatwave", "high_wind"])

    def test_no_alerts_in_normal_weather(self) -> None:
        self.assertEqual(evaluate_extreme_weather_alerts(28.0, 12.0, 5.0), [])


if __name__ == "__main__":
    unittest.main()
