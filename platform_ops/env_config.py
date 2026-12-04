"""Typed environment configuration loader for AgriGuard AI."""

import os
from typing import Mapping


def load_app_settings(env: Mapping[str, str] | None = None) -> dict:
    """Load typed application settings from environment variables."""
    source = os.environ if env is None else env
    return {
        "debug": source.get("AGRIGUARD_DEBUG", "false").lower() in ("1", "true", "yes"),
        "port": int(source.get("AGRIGUARD_PORT", "5000")),
        "db_path": source.get("AGRIGUARD_DB_PATH", "agriguard.db"),
        "log_level": source.get("AGRIGUARD_LOG_LEVEL", "INFO").upper(),
    }
