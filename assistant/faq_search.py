"""Keyword-based agricultural FAQ retrieval."""

from typing import Dict, List


_FAQS: List[Dict[str, str]] = [
    {"topic": "drip", "question": "How does drip irrigation help?", "answer": "Drip irrigation delivers water directly to roots, saving 30-45% water."},
    {"topic": "blight", "question": "How to control late blight?", "answer": "Remove infected leaves and apply copper oxychloride."},
    {"topic": "soil_ph", "question": "What is ideal soil pH?", "answer": "Most crops thrive between pH 6.0 and 7.5."},
]


_STOP_WORDS = {"how", "what", "does", "the", "and", "for"}


def search_faqs(query: str) -> List[Dict[str, str]]:
    """Return FAQ entries matching any non-stopword token in `query`."""
    tokens = {
        t.strip("?.,!").lower()
        for t in query.split()
        if len(t) > 2 and t.strip("?.,!").lower() not in _STOP_WORDS
    }
    return [
        faq for faq in _FAQS
        if any(tok in faq["question"].lower() or tok in faq["answer"].lower() for tok in tokens)
    ]
