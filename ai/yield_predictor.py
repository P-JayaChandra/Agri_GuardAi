"""Crop yield estimation based on health index and soil fertility."""

from typing import Dict


def predict_expected_yield(
    baseline_quintals_per_ha: float,
    health_index: float,
    fertility_score: float,
    area_hectares: float = 1.0,
) -> Dict[str, float]:
    """Estimate expected harvest quintals from crop health and soil fertility."""
    if baseline_quintals_per_ha <= 0 or area_hectares <= 0:
        raise ValueError("baseline_quintals_per_ha and area_hectares must be positive")
    factor = max(0.2, min(1.2, (health_index / 100.0) * 0.6 + (fertility_score / 100.0) * 0.4))
    per_ha = round(baseline_quintals_per_ha * factor, 2)
    total = round(per_ha * area_hectares, 2)
    return {"expected_quintals_per_ha": per_ha, "total_expected_quintals": total}
