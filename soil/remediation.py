"""Soil pH remediation recommendations (lime vs. gypsum/sulfur)."""

from typing import Dict


def recommend_ph_remediation(ph: float) -> Dict[str, str]:
    """Recommend soil amendment based on pH level."""
    if ph < 5.5:
        return {"status": "acidic", "amendment": "agricultural_lime", "action": "Apply lime to raise soil pH."}
    if ph > 7.8:
        return {"status": "alkaline", "amendment": "gypsum_or_sulfur", "action": "Apply gypsum or elemental sulfur to lower pH."}
    return {"status": "optimal", "amendment": "none", "action": "No pH amendment required."}
