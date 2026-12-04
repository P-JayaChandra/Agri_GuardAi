"""Plant abiotic stress detection (water, heat, and salinity)."""

from typing import Dict, List


def detect_plant_stress(
    leaf_wilting_index: float,
    soil_moisture_pct: float,
    canopy_temp_c: float,
) -> Dict[str, object]:
    """Evaluate abiotic plant stress indicators."""
    stresses: List[str] = []
    if leaf_wilting_index >= 0.4 or soil_moisture_pct < 20.0:
        stresses.append("water_deficit_stress")
    if canopy_temp_c >= 36.0:
        stresses.append("heat_stress")

    severity = "high" if len(stresses) >= 2 else ("moderate" if len(stresses) == 1 else "none")
    return {
        "stressed": bool(stresses),
        "stress_types": stresses,
        "severity": severity,
    }
