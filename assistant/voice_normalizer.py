"""Speech-to-text transcript normalization for agricultural voice queries."""

import re


_WHITESPACE_RE = re.compile(r"\s+")


def normalize_voice_transcript(transcript: str) -> str:
    """Clean filler whitespace and normalize common speech-to-text artifacts."""
    cleaned = _WHITESPACE_RE.sub(" ", transcript).strip()
    return cleaned
