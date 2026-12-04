"""Solar radiation and photosynthesis light-adequacy estimator."""

from typing import Dict


def assess_solar_adequacy(sunshine_hours: float, cloud_cover_pct: float) -> Dict[str, object]:
    """Estimate photosynthetically active radiation adequacy."""
    if sunshine_hours < 0 or not (0.0 <= cloud_cover_pct <= 100.0):
        raise ValueError("Invalid sunshine_hours or cloud_cover_pct")
    effective_hours = round(sunshine_hours * (1.0 - (cloud_cover_pct / 100.0) * 0.6), 2)
    status = "optimal" if effective_hours >= 5.0 else ("moderate" if effective_hours >= 3.0 else "low_light")
    return {"effective_sunshine_hours": effective_hours, "light_status": status}
