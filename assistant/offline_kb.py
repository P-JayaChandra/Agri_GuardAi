"""Offline agricultural knowledge-base fallback responses."""

from typing import Dict


_OFFLINE_RESPONSES: Dict[str, Dict[str, str]] = {
    "disease": {
        "en": "Isolate affected leaves, avoid overhead watering, and upload a clear leaf photo for diagnosis.",
        "te": "బాధిత ఆకులను వేరు చేయండి, పైనుంచి నీరు పోయకండి, మరియు నిర్ధారణ కోసం స్పష్టమైన ఫోటో అప్‌లోడ్ చేయండి.",
    },
    "weather": {
        "en": "Check local rainfall and wind speed before spraying pesticides or fertilizers.",
        "te": "పురుగుమందులు లేదా ఎరువులు చల్లే ముందు స్థానిక వర్షం మరియు గాలి వేగాన్ని తనిఖీ చేయండి.",
    },
    "market": {
        "en": "Compare nearby mandi prices after subtracting transport costs before selling.",
        "te": "అమ్మకానికి ముందు రవాణా ఖర్చులను తీసివేసి సమీప మార్కెట్ ధరలను పోల్చండి.",
    },
    "irrigation": {
        "en": "Irrigate during early morning or evening to minimize evaporation loss.",
        "te": "ఆవిరి నష్టాన్ని తగ్గించడానికి ఉదయం లేదా సాయంత్రం నీటిపారుదల చేయండి.",
    },
    "general": {
        "en": "AgriGuard AI offline mode is active. Ask about crop disease, weather, irrigation, or mandi prices.",
        "te": "AgriGuard AI ఆఫ్‌లైన్ మోడ్‌లో ఉంది. పంట తెగుళ్లు, వాతావరణం, నీటిపారుదల లేదా మార్కెట్ ధరల గురించి అడగండి.",
    },
}


def get_offline_response(intent: str, language: str = "en") -> str:
    """Return an offline fallback advisory for `intent` and `language`."""
    entry = _OFFLINE_RESPONSES.get(intent, _OFFLINE_RESPONSES["general"])
    return entry.get(language, entry["en"])
