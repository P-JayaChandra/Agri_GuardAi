"""Soil moisture-based irrigation scheduling."""

from typing import Dict


def recommend_irrigation_schedule(
    soil_moisture_pct: float,
    field_capacity_pct: float = 40.0,
    wilting_point_pct: float = 15.0,
) -> Dict[str, object]:
    """Recommend irrigation timing and priority based on moisture thresholds."""
    if wilting_point_pct >= field_capacity_pct:
        raise ValueError("wilting_point_pct must be less than field_capacity_pct")

    trigger_threshold = wilting_point_pct + 0.4 * (field_capacity_pct - wilting_point_pct)
    if soil_moisture_pct <= wilting_point_pct:
        return {"irrigate_now": True, "priority": "urgent", "target_moisture_pct": field_capacity_pct}
    if soil_moisture_pct <= trigger_threshold:
        return {"irrigate_now": True, "priority": "scheduled", "target_moisture_pct": field_capacity_pct}
    return {"irrigate_now": False, "priority": "none", "target_moisture_pct": field_capacity_pct}
