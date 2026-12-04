"""Historical risk analytics and trend direction detection."""

from typing import Dict, Sequence


def analyze_risk_trend(scores: Sequence[float]) -> Dict[str, object]:
    """Compute average, peak, and trend direction from historical risk scores."""
    if not scores:
        raise ValueError("scores must not be empty")
    avg = round(sum(scores) / len(scores), 2)
    peak = max(scores)
    if len(scores) >= 2 and scores[-1] > scores[0]:
        trend = "worsening"
    elif len(scores) >= 2 and scores[-1] < scores[0]:
        trend = "improving"
    else:
        trend = "stable"
    return {"average_score": avg, "peak_score": peak, "trend": trend}
