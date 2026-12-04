"""Text-to-speech (TTS) response formatter for voice-friendly advisories."""

import re


_UNITS_RE = re.compile(r"\bkg/ha\b", re.IGNORECASE)


def format_for_tts(text: str) -> str:
    """Expand abbreviations and clean symbols for natural speech synthesis."""
    cleaned = _UNITS_RE.sub("kilograms per hectare", text)
    cleaned = cleaned.replace("%", " percent")
    return " ".join(cleaned.split())
