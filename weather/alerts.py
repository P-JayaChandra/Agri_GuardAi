"""Extreme weather alert generation for agricultural advisories."""

from typing import Dict, List


def evaluate_extreme_weather_alerts(
    temp_c: float,
    wind_kmh: float,
    rainfall_mm_24h: float,
) -> List[Dict[str, str]]:
    """Generate actionable extreme weather alerts from meteorological thresholds."""
    alerts: List[Dict[str, str]] = []
    if temp_c >= 42.0:
        alerts.append({"type": "heatwave", "severity": "critical", "message": "Extreme heatwave risk; schedule evening irrigation."})
    if wind_kmh >= 55.0:
        alerts.append({"type": "high_wind", "severity": "warning", "message": "High wind advisory; delay foliar spraying."})
    if rainfall_mm_24h >= 100.0:
        alerts.append({"type": "heavy_rain", "severity": "critical", "message": "Heavy rainfall alert; clear field drainage channels."})
    return alerts
