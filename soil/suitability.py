"""Soil-to-crop suitability recommendations."""

from typing import Dict, List


_CROP_SOIL_PROFILES = {
    "paddy": {"ph_min": 5.5, "ph_max": 7.0, "moisture_min": 50.0},
    "wheat": {"ph_min": 6.0, "ph_max": 7.5, "moisture_min": 30.0},
    "cotton": {"ph_min": 6.0, "ph_max": 8.0, "moisture_min": 25.0},
    "groundnut": {"ph_min": 5.5, "ph_max": 7.0, "moisture_min": 20.0},
}


def recommend_suitable_crops(ph: float, soil_moisture_pct: float) -> List[str]:
    """Return crops whose pH and moisture profiles match the given soil."""
    suitable: List[str] = []
    for crop, profile in _CROP_SOIL_PROFILES.items():
        if profile["ph_min"] <= ph <= profile["ph_max"] and soil_moisture_pct >= profile["moisture_min"]:
            suitable.append(crop)
    return suitable
