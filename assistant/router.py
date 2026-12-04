"""Multilingual (English & Telugu) agricultural intent router."""

from typing import Dict


_INTENT_KEYWORDS = {
    "disease": ("disease", "blight", "spot", "leaf", "తెగులు", "ఆకు"),
    "weather": ("rain", "weather", "wind", "temp", "వర్షం", "వాతావరణం"),
    "market": ("price", "mandi", "sell", "ధర", "మార్కెట్"),
    "irrigation": ("water", "irrigate", "moisture", "నీరు", "నీటిపారుదల"),
}


def route_farmer_query(query: str, language: str = "en") -> Dict[str, str]:
    """Classify a farmer query into an agricultural domain intent."""
    lowered = query.lower()
    detected_intent = "general"
    for intent, keywords in _INTENT_KEYWORDS.items():
        if any(kw in lowered for kw in keywords):
            detected_intent = intent
            break
    return {"intent": detected_intent, "language": language}
