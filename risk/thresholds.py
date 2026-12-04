"""Dynamic crop-specific risk threshold profiles."""

from typing import Dict


_DEFAULT_THRESHOLDS = {"moderate": 35.0, "high": 65.0}

_CROP_THRESHOLDS: Dict[str, Dict[str, float]] = {
    "paddy": {"moderate": 30.0, "high": 60.0},
    "cotton": {"moderate": 40.0, "high": 70.0},
    "tomato": {"moderate": 25.0, "high": 55.0},
}


def classify_with_crop_threshold(crop: str, score: float) -> str:
    """Classify a 0-100 risk score using crop-specific thresholds."""
    thresholds = _CROP_THRESHOLDS.get(crop.lower(), _DEFAULT_THRESHOLDS)
    if score >= thresholds["high"]:
        return "high"
    if score >= thresholds["moderate"]:
        return "moderate"
    return "low"
