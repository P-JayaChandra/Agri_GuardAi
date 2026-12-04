"""Soil moisture deficit calculation in root-zone millimeters."""


def calculate_moisture_deficit_mm(
    field_capacity_pct: float,
    current_moisture_pct: float,
    root_depth_mm: float = 300.0,
) -> float:
    """Compute root-zone soil moisture deficit in millimeters."""
    if root_depth_mm <= 0:
        raise ValueError("root_depth_mm must be positive")
    deficit_pct = max(0.0, field_capacity_pct - current_moisture_pct)
    return round((deficit_pct / 100.0) * root_depth_mm, 2)
