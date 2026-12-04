"""Crop water requirement and evapotranspiration estimation."""

from typing import Dict


def estimate_irrigation_need(
    et0_mm_day: float,
    crop_coefficient_kc: float,
    effective_rain_mm: float,
    area_hectares: float = 1.0,
) -> Dict[str, float]:
    """Estimate net daily irrigation depth (mm) and volume (liters)."""
    if et0_mm_day < 0 or crop_coefficient_kc <= 0 or area_hectares <= 0:
        raise ValueError("Invalid evapotranspiration, Kc, or area parameter")
    crop_etc = et0_mm_day * crop_coefficient_kc
    net_mm = max(0.0, round(crop_etc - max(0.0, effective_rain_mm), 2))
    liters = round(net_mm * area_hectares * 10000.0, 2)
    return {"net_irrigation_mm": net_mm, "volume_liters": liters}
