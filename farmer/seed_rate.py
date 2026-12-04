"""Seed rate calculator adjusted for germination percentage."""


def calculate_seed_required_kg(
    recommended_kg_per_ha: float,
    area_hectares: float,
    germination_pct: float = 85.0,
) -> float:
    """Compute total seed weight (kg) adjusted for germination rate."""
    if recommended_kg_per_ha <= 0 or area_hectares <= 0 or not (10.0 <= germination_pct <= 100.0):
        raise ValueError("Invalid seed rate, area, or germination percentage")
    adjusted_rate = recommended_kg_per_ha * (100.0 / germination_pct)
    return round(adjusted_rate * area_hectares, 2)
