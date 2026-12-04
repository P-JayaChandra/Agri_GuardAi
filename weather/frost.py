"""Frost and cold-wave risk advisory for sensitive crops."""

from typing import Dict


def evaluate_frost_risk(min_temp_c: float, dew_point_c: float) -> Dict[str, object]:
    """Evaluate overnight frost risk from minimum temperature and dew point."""
    if min_temp_c <= 2.0:
        risk = "high"
    elif min_temp_c <= 6.0 and dew_point_c <= 3.0:
        risk = "moderate"
    else:
        risk = "low"
    return {"frost_risk": risk, "protect_seedlings": risk in ("high", "moderate")}
