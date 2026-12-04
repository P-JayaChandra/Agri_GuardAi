"""Post-harvest storage vs. immediate-sale advisory."""

from typing import Dict


def evaluate_storage_vs_sale(
    current_price: float,
    expected_future_price: float,
    storage_cost_per_month: float,
    months: int = 2,
) -> Dict[str, object]:
    """Compare immediate sale against holding inventory in storage."""
    if months < 0 or storage_cost_per_month < 0:
        raise ValueError("months and storage_cost_per_month must be non-negative")
    net_future = round(expected_future_price - (storage_cost_per_month * months), 2)
    gain = round(net_future - current_price, 2)
    recommendation = "store" if gain > 0 else "sell_now"
    return {
        "recommendation": recommendation,
        "net_future_price": net_future,
        "expected_gain_per_quintal": gain,
    }
