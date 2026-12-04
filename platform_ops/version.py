"""Build and version metadata helper for AgriGuard AI."""

from typing import Dict


APP_NAME = "AgriGuard AI"
APP_VERSION = "2.0.0"


def get_version_info() -> Dict[str, str]:
    """Return structured application name and semantic version."""
    return {"app": APP_NAME, "version": APP_VERSION}
