"""Drought risk prediction based on rainfall deficit and soil moisture."""

from typing import Dict


def predict_drought_risk(
    rainfall_mm_30d: float,
    normal_rainfall_mm_30d: float,
    soil_moisture_pct: float,
) -> Dict[str, object]:
    """Compute drought risk score (0-100) and risk level."""
    if normal_rainfall_mm_30d <= 0:
        raise ValueError("normal_rainfall_mm_30d must be positive")
    deficit_ratio = max(0.0, (normal_rainfall_mm_30d - rainfall_mm_30d) / normal_rainfall_mm_30d)
    moisture_penalty = max(0.0, (30.0 - soil_moisture_pct) / 30.0)
    score = min(100.0, round((deficit_ratio * 60.0) + (moisture_penalty * 40.0), 2))

    level = "high" if score >= 65.0 else ("moderate" if score >= 35.0 else "low")
    return {"drought_score": score, "level": level}
