"""Configuration validation utilities for AgriGuard AI."""

from typing import Any, Dict, Iterable, List

from core.exceptions import ValidationError


def validate_required_keys(config: Dict[str, Any], required_keys: Iterable[str]) -> None:
    """Ensure all required configuration keys are present and non-empty."""
    missing: List[str] = [
        key for key in required_keys if key not in config or config[key] in (None, "")
    ]
    if missing:
        raise ValidationError(
            "Missing required configuration keys",
            details={"missing_keys": missing},
        )


def validate_port(port: Any) -> int:
    """Validate that a port number is an integer between 1 and 65535."""
    if isinstance(port, bool) or not isinstance(port, int):
        raise ValidationError("Port must be an integer", details={"port": port})
    if port < 1 or port > 65535:
        raise ValidationError(
            "Port must be between 1 and 65535",
            details={"port": port},
        )
    return port
