"""Soil organic carbon (SOC) health classification."""

from typing import Dict


def classify_organic_carbon(soc_pct: float) -> Dict[str, object]:
    """Classify soil organic carbon percentage into low, medium, or high."""
    if soc_pct < 0:
        raise ValueError("soc_pct must be non-negative")
    if soc_pct >= 0.75:
        rating = "high"
    elif soc_pct >= 0.50:
        rating = "medium"
    else:
        rating = "low"
    return {"soc_pct": soc_pct, "rating": rating, "compost_recommended": soc_pct < 0.50}
