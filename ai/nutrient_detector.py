"""Nutrient deficiency detection from leaf color and soil NPK signals."""

from typing import Dict, List


def detect_nutrient_deficiency(
    chlorosis_ratio: float,
    purpling_ratio: float,
    tip_burn_ratio: float,
) -> Dict[str, object]:
    """Identify likely N/P/K deficiencies from leaf visual ratios."""
    deficiencies: List[str] = []
    if chlorosis_ratio >= 0.25:
        deficiencies.append("nitrogen_deficiency")
    if purpling_ratio >= 0.20:
        deficiencies.append("phosphorus_deficiency")
    if tip_burn_ratio >= 0.20:
        deficiencies.append("potassium_deficiency")

    status = "balanced" if not deficiencies else "deficient"
    return {
        "status": status,
        "deficiencies": deficiencies,
    }
