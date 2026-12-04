"""Confidence calibration and uncertainty flagging for AI predictions."""

import math
from typing import Dict, List


def temperature_scale_logits(logits: List[float], temperature: float = 1.0) -> List[float]:
    """Apply temperature scaling and softmax to raw model logits."""
    if temperature <= 0:
        raise ValueError("temperature must be positive")
    if not logits:
        raise ValueError("logits must not be empty")
    scaled = [x / temperature for x in logits]
    max_val = max(scaled)
    exps = [math.exp(x - max_val) for x in scaled]
    total = sum(exps)
    return [round(e / total, 4) for e in exps]


def evaluate_uncertainty(probabilities: List[float], threshold: float = 0.6) -> Dict[str, object]:
    """Flag predictions with low top-class confidence for expert review."""
    top_prob = max(probabilities)
    return {
        "top_confidence": top_prob,
        "needs_expert_review": top_prob < threshold,
    }
