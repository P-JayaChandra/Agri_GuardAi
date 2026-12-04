"""Treatment and organic/chemical advisory recommender for crop diseases."""

from typing import Dict


_TREATMENT_MAP: Dict[str, Dict[str, str]] = {
    "late_blight": {
        "organic": "Remove infected leaves and spray copper oxychloride or Bordeaux mixture.",
        "chemical": "Apply metalaxyl + mancozeb as per label dosage.",
    },
    "early_leaf_spot": {
        "organic": "Spray neem oil (3 ml/L) and improve field air circulation.",
        "chemical": "Apply chlorothalonil or azoxystrobin.",
    },
    "healthy": {
        "organic": "Continue regular monitoring and balanced nutrition.",
        "chemical": "No chemical treatment required.",
    },
}


def recommend_treatment(disease: str) -> Dict[str, str]:
    """Return organic and chemical treatment options for a diagnosed disease."""
    return _TREATMENT_MAP.get(
        disease,
        {
            "organic": "Isolate affected plants and consult an agricultural expert.",
            "chemical": "Await expert confirmation before applying targeted pesticides.",
        },
    )
