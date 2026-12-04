"""Pesticide spraying safety check based on wind speed and rain probability."""

from typing import Dict


def check_spray_safety(wind_kmh: float, rain_prob_pct: float) -> Dict[str, object]:
    """Return whether spraying is safe and the reason if unsafe."""
    if wind_kmh < 0 or not (0.0 <= rain_prob_pct <= 100.0):
        raise ValueError("Invalid wind_kmh or rain_prob_pct")
    if wind_kmh >= 18.0:
        return {"safe": False, "reason": "high_wind_drift"}
    if rain_prob_pct >= 40.0:
        return {"safe": False, "reason": "rain_washout_risk"}
    return {"safe": True, "reason": "optimal_conditions"}
