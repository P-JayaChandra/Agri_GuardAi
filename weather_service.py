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
