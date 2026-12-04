"""Farm break-even price per quintal calculator."""


def calculate_breakeven_price(total_cost: float, expected_quintals: float) -> float:
    """Compute minimum selling price per quintal to cover total cultivation cost."""
    if total_cost < 0 or expected_quintals <= 0:
        raise ValueError("total_cost must be >= 0 and expected_quintals must be > 0")
    return round(total_cost / expected_quintals, 2)
