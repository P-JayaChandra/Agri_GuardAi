"""Crop disease classification and severity estimation."""

from typing import Dict


def classify_leaf_disease(
    lesion_ratio: float,
    yellowing_index: float,
    humidity_pct: float,
) -> Dict[str, object]:
    """Classify likely leaf disease and severity from visual and weather signals."""
    if not (0.0 <= lesion_ratio <= 1.0):
        raise ValueError("lesion_ratio must be between 0.0 and 1.0")
    if not (0.0 <= yellowing_index <= 1.0):
        raise ValueError("yellowing_index must be between 0.0 and 1.0")

    if lesion_ratio < 0.05 and yellowing_index < 0.1:
        disease = "healthy"
        confidence = 0.92
    elif lesion_ratio >= 0.25 and humidity_pct >= 75.0:
        disease = "late_blight"
        confidence = min(0.95, round(0.65 + lesion_ratio * 0.5, 2))
    elif yellowing_index >= 0.35:
        disease = "leaf_rust_or_chlorosis"
        confidence = min(0.90, round(0.60 + yellowing_index * 0.4, 2))
    else:
        disease = "early_leaf_spot"
        confidence = 0.72

    severity = "none" if disease == "healthy" else (
        "high" if lesion_ratio >= 0.3 else ("medium" if lesion_ratio >= 0.12 else "low")
    )
    return {
        "disease": disease,
        "severity": severity,
        "confidence": confidence,
    }
