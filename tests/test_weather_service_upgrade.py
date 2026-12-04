"""Unit tests for WeatherService upgrades."""

import unittest

from weather_service import WeatherService


class TestWeatherServiceUpgrade(unittest.TestCase):
    def test_anomaly_detection_and_risk_score(self) -> None:
        payload = {
            "temperature_celsius": 41,
            "humidity_percent": 85,
            "rainfall_last_24h_mm": 70,
            "wind_speed_kmh": 20,
        }
        anomalies = WeatherService.detect_weather_anomalies(payload)
        self.assertIn("heatwave_risk", anomalies)
        self.assertIn("heavy_rainfall_risk", anomalies)

        scores = WeatherService.calculate_weather_risk_score(payload)
        self.assertGreaterEqual(scores["climate_risk"], 60)

        advisory = WeatherService.get_crop_weather_advisory("paddy", payload)
        self.assertIn("paddy", advisory)

    def test_invalid_humidity_raises(self) -> None:
        with self.assertRaises(ValueError):
            WeatherService.validate_weather_payload({"humidity_percent": 120})


if __name__ == "__main__":
    unittest.main()
