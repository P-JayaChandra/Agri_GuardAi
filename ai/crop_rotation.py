"""Crop rotation recommender to break pest cycles and restore soil nitrogen."""

from typing import List


_ROTATION_MAP = {
    "paddy": ["green_gram", "black_gram", "groundnut"],
    "cotton": ["sorghum", "chickpea", "soybean"],
    "wheat": ["moong", "soybean", "maize"],
    "tomato": ["marigold", "onion", "maize"],
}


def recommend_next_crop(previous_crop: str) -> List[str]:
    """Return recommended next-season rotation crops."""
    return _ROTATION_MAP.get(previous_crop.lower(), ["legume_cover_crop", "millet"])
