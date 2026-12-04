"""Soil fertility scoring based on pH and N/P/K levels."""

from typing import Dict


def score_soil_fertility(
    ph: float,
    nitrogen_kg_ha: float,
    phosphorus_kg_ha: float,
    potassium_kg_ha: float,
) -> Dict[str, object]:
    """Compute a 0-100 soil fertility score and rating."""
    ph_score = 25.0 if 6.0 <= ph <= 7.5 else max(0.0, 25.0 - abs(ph - 6.75) * 10.0)
    n_score = min(25.0, (nitrogen_kg_ha / 280.0) * 25.0)
    p_score = min(25.0, (phosphorus_kg_ha / 25.0) * 25.0)
    k_score = min(25.0, (potassium_kg_ha / 280.0) * 25.0)

    total = round(ph_score + n_score + p_score + k_score, 2)
    rating = "high" if total >= 75.0 else ("medium" if total >= 45.0 else "low")
    return {"fertility_score": total, "rating": rating}
