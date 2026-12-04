"""Crop damage classification and insurance-claim severity estimation."""

from typing import Dict


def estimate_crop_damage(affected_area_pct: float, yield_loss_pct: float) -> Dict[str, object]:
    """Classify crop damage tier for advisory and insurance reporting."""
    if not (0.0 <= affected_area_pct <= 100.0) or not (0.0 <= yield_loss_pct <= 100.0):
        raise ValueError("Percentages must be in [0, 100]")
    index = round((affected_area_pct * 0.5) + (yield_loss_pct * 0.5), 2)
    tier = "severe" if index >= 50.0 else ("moderate" if index >= 20.0 else "minor")
    return {"damage_index": index, "tier": tier, "claim_eligible": index >= 33.0}
