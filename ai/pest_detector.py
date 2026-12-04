"""Pest detection and infestation level estimation."""

from typing import Dict


def detect_pest_infestation(
    chewed_edge_ratio: float,
    spot_cluster_count: int,
    temp_c: float,
) -> Dict[str, object]:
    """Estimate pest infestation likelihood and recommended action."""
    if not (0.0 <= chewed_edge_ratio <= 1.0):
        raise ValueError("chewed_edge_ratio must be between 0.0 and 1.0")
    if spot_cluster_count < 0:
        raise ValueError("spot_cluster_count must be non-negative")

    score = chewed_edge_ratio * 60.0 + min(spot_cluster_count, 20) * 1.5
    if 24.0 <= temp_c <= 34.0:
        score += 10.0
    score = min(100.0, round(score, 2))

    if score >= 60.0:
        level = "high"
        pest_group = "chewing_caterpillar_or_borer"
    elif score >= 30.0:
        level = "moderate"
        pest_group = "sap_sucking_aphid_or_whitefly"
    else:
        level = "low"
        pest_group = "none_detected"

    return {
        "infestation_score": score,
        "level": level,
        "suspected_pest_group": pest_group,
    }
