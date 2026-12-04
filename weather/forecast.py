"""Weather forecast aggregation and spraying-window suitability."""

from typing import Dict, List


def summarize_forecast_window(daily_forecasts: List[Dict[str, float]]) -> Dict[str, object]:
    """Summarize multi-day forecast metrics and spraying suitability."""
    if not daily_forecasts:
        raise ValueError("daily_forecasts must not be empty")

    avg_temp = round(sum(d["temp_c"] for d in daily_forecasts) / len(daily_forecasts), 2)
    total_rain = round(sum(d.get("rain_mm", 0.0) for d in daily_forecasts), 2)
    max_wind = max(d.get("wind_kmh", 0.0) for d in daily_forecasts)

    spray_safe = total_rain < 5.0 and max_wind < 20.0
    return {
        "days": len(daily_forecasts),
        "avg_temp_c": avg_temp,
        "total_rain_mm": total_rain,
        "max_wind_kmh": max_wind,
        "spray_safe": spray_safe,
    }
