"""Explainable AI (XAI) feature attribution for crop diagnosis."""

from typing import Dict, List


def compute_feature_attributions(
    feature_weights: Dict[str, float],
    top_k: int = 3,
) -> List[Dict[str, object]]:
    """Normalize feature contributions and return top-k drivers."""
    if not feature_weights:
        return []
    total = sum(abs(v) for v in feature_weights.values())
    if total == 0:
        return [{"feature": k, "contribution_pct": 0.0} for k in list(feature_weights)[:top_k]]

    ranked = sorted(feature_weights.items(), key=lambda item: abs(item[1]), reverse=True)
    return [
        {
            "feature": name,
            "contribution_pct": round((abs(val) / total) * 100.0, 2),
        }
        for name, val in ranked[:top_k]
    ]
