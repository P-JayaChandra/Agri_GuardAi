"""Quality-grade price adjustment for agricultural commodities."""


_GRADE_MULTIPLIERS = {
    "A": 1.12,
    "B": 1.0,
    "C": 0.85,
}


def adjust_price_for_grade(base_price: float, grade: str) -> float:
    """Adjust base mandi price by quality grade (A, B, or C)."""
    if base_price < 0:
        raise ValueError("base_price must be non-negative")
    multiplier = _GRADE_MULTIPLIERS.get(grade.upper())
    if multiplier is None:
        raise ValueError(f"Unsupported grade: {grade}")
    return round(base_price * multiplier, 2)
