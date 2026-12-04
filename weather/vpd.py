"""Vapor Pressure Deficit (VPD) calculator for crop transpiration analysis."""

import math
from typing import Dict


def calculate_vpd_kpa(temp_c: float, relative_humidity_pct: float) -> Dict[str, object]:
    """Compute Vapor Pressure Deficit (kPa) and fungal/transpiration advisory."""
    if not (0.0 <= relative_humidity_pct <= 100.0):
        raise ValueError("relative_humidity_pct must be in [0, 100]")
    svp = 0.6108 * math.exp((17.27 * temp_c) / (temp_c + 237.3))
    avp = svp * (relative_humidity_pct / 100.0)
    vpd = round(max(0.0, svp - avp), 3)
    status = "high_fungal_risk" if vpd < 0.4 else ("optimal" if vpd <= 1.2 else "high_transpiration")
    return {"vpd_kpa": vpd, "status": status}
