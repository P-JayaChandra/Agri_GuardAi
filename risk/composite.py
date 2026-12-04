"""Composite multi-factor agricultural risk aggregation."""

from typing import Dict


def compute_composite_risk(
    drought_score: float,
    flood_score: float,
    heat_score: float,
    disease_score: float = 0.0,
) -> Dict[str, object]:
    """Aggregate climate and biological risk scores into a weighted composite score."""
    weighted = (
        drought_score * 0.30
        + flood_score * 0.25
        + heat_score * 0.25
        + disease_score * 0.20
    )
    score = min(100.0, round(weighted, 2))
    level = "high" if score >= 60.0 else ("moderate" if score >= 30.0 else "low")
    return {"composite_score": score, "level": level}
