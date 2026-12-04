"""Minimum Support Price (MSP) vs. mandi market price comparator."""

from typing import Dict


def compare_with_msp(mandi_price: float, msp_price: float) -> Dict[str, object]:
    """Compare mandi price against government Minimum Support Price (MSP)."""
    if msp_price <= 0:
        raise ValueError("msp_price must be positive")
    diff = round(mandi_price - msp_price, 2)
    pct = round((diff / msp_price) * 100.0, 2)
    return {
        "above_msp": diff >= 0,
        "difference": diff,
        "difference_pct": pct,
    }
