"""Water conservation and drip-efficiency analytics."""

from typing import Dict


def calculate_water_savings(
    flood_liters: float,
    drip_efficiency: float = 0.90,
    flood_efficiency: float = 0.55,
) -> Dict[str, float]:
    """Estimate water saved (liters and %) when switching from flood to drip irrigation."""
    if flood_liters < 0:
        raise ValueError("flood_liters must be non-negative")
    if not (0 < flood_efficiency <= 1.0 and 0 < drip_efficiency <= 1.0):
        raise ValueError("efficiencies must be in (0, 1]")

    effective_crop_water = flood_liters * flood_efficiency
    drip_liters = round(effective_crop_water / drip_efficiency, 2)
    saved_liters = max(0.0, round(flood_liters - drip_liters, 2))
    saved_pct = round((saved_liters / flood_liters) * 100.0, 2) if flood_liters > 0 else 0.0
    return {
        "drip_liters": drip_liters,
        "saved_liters": saved_liters,
        "saved_pct": saved_pct,
    }
