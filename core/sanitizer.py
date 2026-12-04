"""Input sanitization and coordinate validation helpers."""

import re
from typing import Tuple

from core.exceptions import ValidationError

_CONTROL_CHARS_RE = re.compile(r"[\x00-\x1f\x7f]")
_CROP_NAME_RE = re.compile(r"^[A-Za-z0-9\s\-_]{1,64}$")


def sanitize_text(value: str, max_length: int = 500) -> str:
    """Strip control characters, collapse outer whitespace, and enforce max_length."""
    if not isinstance(value, str):
        raise ValidationError("Expected a string value")
    cleaned = _CONTROL_CHARS_RE.sub("", value).strip()
    if len(cleaned) > max_length:
        cleaned = cleaned[:max_length]
    return cleaned


def sanitize_crop_name(crop_name: str) -> str:
    """Validate and normalize a crop name."""
    cleaned = sanitize_text(crop_name, max_length=64)
    if not cleaned or not _CROP_NAME_RE.match(cleaned):
        raise ValidationError(
            "Invalid crop name",
            details={"crop_name": crop_name},
        )
    return cleaned


def validate_coordinates(latitude: float, longitude: float) -> Tuple[float, float]:
    """Validate geographic latitude and longitude bounds."""
    if not isinstance(latitude, (int, float)) or isinstance(latitude, bool):
        raise ValidationError("Latitude must be a number", details={"latitude": latitude})
    if not isinstance(longitude, (int, float)) or isinstance(longitude, bool):
        raise ValidationError("Longitude must be a number", details={"longitude": longitude})
    if latitude < -90.0 or latitude > 90.0:
        raise ValidationError("Latitude out of range [-90, 90]", details={"latitude": latitude})
    if longitude < -180.0 or longitude > 180.0:
        raise ValidationError("Longitude out of range [-180, 180]", details={"longitude": longitude})
    return float(latitude), float(longitude)
