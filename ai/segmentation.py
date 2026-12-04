"""Leaf and vegetation segmentation utilities using color-index heuristics."""

from typing import Dict, List, Sequence, Tuple


def excess_green_index(r: float, g: float, b: float) -> float:
    """Compute Excess Green (ExG = 2G - R - B) for normalized RGB values."""
    return round(2.0 * g - r - b, 4)


def segment_leaf_pixels(
    pixels: Sequence[Tuple[float, float, float]],
    exg_threshold: float = 0.05,
) -> Dict[str, object]:
    """Classify pixels into healthy vegetation vs. non-leaf/lesion mask."""
    if not pixels:
        raise ValueError("pixels must not be empty")
    mask: List[bool] = [excess_green_index(r, g, b) >= exg_threshold for r, g, b in pixels]
    vegetation_count = sum(1 for m in mask if m)
    ratio = round(vegetation_count / len(pixels), 4)
    return {
        "total_pixels": len(pixels),
        "vegetation_pixels": vegetation_count,
        "vegetation_ratio": ratio,
        "mask": mask,
    }
