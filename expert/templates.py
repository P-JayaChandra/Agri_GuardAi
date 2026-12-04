"""Reusable expert advisory templates for common crop issues."""

from typing import Dict


_TEMPLATES: Dict[str, str] = {
    "fungal_blight": "Remove infected foliage, avoid evening overhead irrigation, and apply copper fungicide.",
    "nitrogen_low": "Apply split top-dressing of urea or neem-coated nitrogen fertilizer.",
    "pest_borer": "Install pheromone traps (5/acre) and inspect stem nodes for early larval entry.",
}


def render_advisory_template(template_key: str, crop: str) -> str:
    """Render an expert advisory template prefixed with the target crop."""
    body = _TEMPLATES.get(template_key)
    if body is None:
        raise KeyError(f"Unknown advisory template: {template_key}")
    return f"[{crop.upper()}] {body}"
