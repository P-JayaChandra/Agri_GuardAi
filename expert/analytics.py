"""Expert performance and SLA analytics."""

from typing import Dict, Sequence


def compute_expert_metrics(
    response_times_minutes: Sequence[float],
    ratings: Sequence[float],
) -> Dict[str, float]:
    """Compute average response time and satisfaction rating for an expert."""
    avg_response = round(sum(response_times_minutes) / len(response_times_minutes), 2) if response_times_minutes else 0.0
    avg_rating = round(sum(ratings) / len(ratings), 2) if ratings else 0.0
    return {
        "cases_handled": len(response_times_minutes),
        "avg_response_minutes": avg_response,
        "avg_rating": avg_rating,
    }
