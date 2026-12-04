"""Rainwater harvesting volume estimator for farm ponds."""


def estimate_harvested_rainwater_liters(
    catchment_area_m2: float,
    rainfall_mm: float,
    runoff_coefficient: float = 0.80,
) -> float:
    """Estimate liters of rainwater captured from catchment area and rainfall."""
    if catchment_area_m2 < 0 or rainfall_mm < 0 or not (0 < runoff_coefficient <= 1.0):
        raise ValueError("Invalid catchment area, rainfall, or runoff coefficient")
    return round(catchment_area_m2 * rainfall_mm * runoff_coefficient, 2)
