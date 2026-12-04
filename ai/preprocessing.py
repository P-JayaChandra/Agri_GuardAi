"""Image preprocessing utilities for crop and leaf analysis."""

from typing import Dict, List, Sequence, Tuple


def normalize_rgb_pixels(pixels: Sequence[Tuple[int, int, int]]) -> List[Tuple[float, float, float]]:
    """Normalize 8-bit RGB tuples into [0.0, 1.0] floats."""
    normalized: List[Tuple[float, float, float]] = []
    for r, g, b in pixels:
        if not (0 <= r <= 255 and 0 <= g <= 255 and 0 <= b <= 255):
            raise ValueError(f"RGB values must be in [0, 255], got {(r, g, b)}")
        normalized.append((round(r / 255.0, 4), round(g / 255.0, 4), round(b / 255.0, 4)))
    return normalized


def compute_channel_stats(pixels: Sequence[Tuple[float, float, float]]) -> Dict[str, float]:
    """Compute mean R, G, B values for normalized pixels."""
    if not pixels:
        raise ValueError("pixels must not be empty")
    count = len(pixels)
    return {
        "mean_r": round(sum(p[0] for p in pixels) / count, 4),
        "mean_g": round(sum(p[1] for p in pixels) / count, 4),
        "mean_b": round(sum(p[2] for p in pixels) / count, 4),
    }
