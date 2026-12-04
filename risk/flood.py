"""Flood and waterlogging risk prediction."""

from typing import Dict


def predict_flood_risk(
    rainfall_mm_24h: float,
    drainage_capacity_mm_24h: float,
    soil_saturation_pct: float,
) -> Dict[str, object]:
    """Compute flood/waterlogging risk score (0-100) and level."""
    if drainage_capacity_mm_24h <= 0:
        raise ValueError("drainage_capacity_mm_24h must be positive")
    excess_ratio = max(0.0, (rainfall_mm_24h - drainage_capacity_mm_24h) / drainage_capacity_mm_24h)
    saturation_factor = max(0.0, (soil_saturation_pct - 60.0) / 40.0)
    score = min(100.0, round(min(1.0, excess_ratio) * 65.0 + min(1.0, saturation_factor) * 35.0, 2))
    level = "high" if score >= 65.0 else ("moderate" if score >= 35.0 else "low")
    return {"flood_score": score, "level": level}
