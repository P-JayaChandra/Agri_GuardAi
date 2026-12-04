"""Market price trend and short-term moving-average forecasting."""

from typing import Dict, Sequence


def forecast_short_term_price(prices: Sequence[float], window: int = 3) -> Dict[str, object]:
    """Forecast next-period price using a trailing moving average and trend."""
    if not prices or window <= 0:
        raise ValueError("prices must be non-empty and window must be positive")
    recent = list(prices[-window:])
    avg = round(sum(recent) / len(recent), 2)
    trend = "rising" if len(recent) >= 2 and recent[-1] > recent[0] else (
        "falling" if len(recent) >= 2 and recent[-1] < recent[0] else "stable"
    )
    return {"forecast_price": avg, "trend": trend}
