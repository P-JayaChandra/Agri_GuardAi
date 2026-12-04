class WeatherService:
    """
    AgriGuard AI Weather Service Module
    Provides weather data, humidity indices, and precipitation forecasts.
    """

    @staticmethod
    def get_current_weather(location="Vijayawada"):
        return {
            "location": location,
            "temperature_celsius": 29,
            "humidity_percent": 78,
            "condition": "Partly Cloudy with Scattered Heavy Rain",
            "rainfall_last_24h_mm": 46,
            "soil_status": "Moist",
            "soil_condition": "Good",
            "wind_speed_kmh": 14,
            "uv_index": "Moderate (5)",
            "updated_time": "Today, 08:30 AM",
            "forecast_summary": "Rain expected over next 48 hours. Fungal risk high."
        }

    @staticmethod
    def validate_weather_payload(payload):
        """Validate meteorological fields and raise ValueError on invalid ranges."""
        humidity = payload.get("humidity_percent", 0)
        rainfall = payload.get("rainfall_last_24h_mm", 0)
        wind = payload.get("wind_speed_kmh", 0)
        if not (0 <= humidity <= 100):
            raise ValueError("humidity_percent must be between 0 and 100")
        if rainfall < 0 or wind < 0:
            raise ValueError("rainfall_last_24h_mm and wind_speed_kmh must be non-negative")
        return True

    @staticmethod
    def detect_weather_anomalies(payload):
        """Detect extreme weather anomalies from a weather payload."""
        WeatherService.validate_weather_payload(payload)
        anomalies = []
        if payload.get("temperature_celsius", 0) >= 40:
            anomalies.append("heatwave_risk")
        if payload.get("rainfall_last_24h_mm", 0) >= 60:
            anomalies.append("heavy_rainfall_risk")
        if payload.get("wind_speed_kmh", 0) >= 45:
            anomalies.append("high_wind_risk")
        if payload.get("humidity_percent", 0) >= 80:
            anomalies.append("high_humidity_fungal_risk")
        return anomalies

    @staticmethod
    def calculate_weather_risk_score(payload):
        """Compute rainfall, temperature, and composite climate risk (0-100) for RiskEngine."""
        WeatherService.validate_weather_payload(payload)
        rain = payload.get("rainfall_last_24h_mm", 0)
        temp = payload.get("temperature_celsius", 25)
        humidity = payload.get("humidity_percent", 50)

        rain_risk = min(100, int(round((rain / 80.0) * 100)))
        temp_risk = min(100, int(round(max(0, temp - 32) * 8)))
        climate_risk = min(100, int(round(rain_risk * 0.45 + temp_risk * 0.30 + humidity * 0.25)))
        return {
            "rainfall_risk": rain_risk,
            "temperature_risk": temp_risk,
            "climate_risk": climate_risk,
        }

    @staticmethod
    def get_crop_weather_advisory(crop, payload):
        """Return crop-specific weather recommendations."""
        anomalies = WeatherService.detect_weather_anomalies(payload)
        if not anomalies:
            return f"Weather conditions are favorable for {crop}."
        return f"Advisory for {crop}: {', '.join(anomalies)} detected; adjust irrigation and spraying."
