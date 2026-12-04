"""Soil salinity (EC) assessment for crop salt-tolerance."""

from typing import Dict


def assess_soil_salinity(ec_ds_m: float) -> Dict[str, object]:
    """Classify soil electrical conductivity (dS/m) salinity risk."""
    if ec_ds_m < 0:
        raise ValueError("ec_ds_m must be non-negative")
    if ec_ds_m >= 4.0:
        level = "high"
    elif ec_ds_m >= 2.0:
        level = "moderate"
    else:
        level = "normal"
    return {"ec_ds_m": ec_ds_m, "salinity_level": level, "leaching_recommended": ec_ds_m >= 2.0}
