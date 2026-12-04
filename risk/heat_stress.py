"""Heat stress risk prediction for crops."""

from typing import Dict


def predict_heat_stress_risk(
    max_temp_c: float,
    consecutive_hot_days: int,
    crop_optimal_max_c: float = 34.0,
) -> Dict[str, object]:
    """Compute crop heat stress risk score (0-100) and level."""
    temp_excess = max(0.0, max_temp_c - crop_optimal_max_c)
    duration_factor = min(1.0, max(0, consecutive_hot_days) / 7.0)
    score = min(100.0, round((min(1.0, temp_excess / 10.0) * 65.0) + (duration_factor * 35.0), 2))
    level = "high" if score >= 65.0 else ("moderate" if score >= 35.0 else "low")
    return {"heat_stress_score": score, "level": level}
