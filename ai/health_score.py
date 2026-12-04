"""Overall crop health index combining vegetation, disease, and stress signals."""

from typing import Dict


def compute_crop_health_index(
    vegetation_ratio: float,
    lesion_ratio: float,
    stress_penalty: float = 0.0,
) -> Dict[str, object]:
    """Compute a 0-100 crop health index and status label."""
    base = vegetation_ratio * 100.0
    penalty = (lesion_ratio * 80.0) + stress_penalty
    score = max(0.0, min(100.0, round(base - penalty, 2)))
    status = "healthy" if score >= 75.0 else ("watch" if score >= 45.0 else "critical")
    return {"health_index": score, "status": status}
