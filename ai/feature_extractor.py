"""Leaf color-ratio feature extraction for downstream classifiers."""

from typing import Dict, Sequence, Tuple


def extract_color_ratios(pixels: Sequence[Tuple[float, float, float]]) -> Dict[str, float]:
    """Compute green-dominant, yellow-chlorosis, and brown-lesion pixel ratios."""
    if not pixels:
        raise ValueError("pixels must not be empty")
    total = len(pixels)
    green = sum(1 for r, g, b in pixels if g > r and g > b)
    yellow = sum(1 for r, g, b in pixels if r >= 0.6 and g >= 0.6 and b < 0.3)
    brown = sum(1 for r, g, b in pixels if r > g and r > b and g < 0.4)
    return {
        "green_ratio": round(green / total, 4),
        "yellow_ratio": round(yellow / total, 4),
        "brown_ratio": round(brown / total, 4),
    }
