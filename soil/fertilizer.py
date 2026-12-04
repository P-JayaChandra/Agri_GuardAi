"""NPK fertilizer dosage calculator from soil test deficits."""

from typing import Dict


def calculate_fertilizer_dosage(
    target_n_kg_ha: float,
    target_p_kg_ha: float,
    target_k_kg_ha: float,
    available_n_kg_ha: float,
    available_p_kg_ha: float,
    available_k_kg_ha: float,
    area_hectares: float = 1.0,
) -> Dict[str, float]:
    """Compute net N, P, K kg required for the given field area."""
    if area_hectares <= 0:
        raise ValueError("area_hectares must be positive")
    need_n = max(0.0, target_n_kg_ha - available_n_kg_ha) * area_hectares
    need_p = max(0.0, target_p_kg_ha - available_p_kg_ha) * area_hectares
    need_k = max(0.0, target_k_kg_ha - available_k_kg_ha) * area_hectares
    return {
        "nitrogen_kg": round(need_n, 2),
        "phosphorus_kg": round(need_p, 2),
        "potassium_kg": round(need_k, 2),
    }
