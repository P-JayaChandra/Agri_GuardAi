"""Feature flag registry for safe progressive rollouts."""

from typing import Dict


class FeatureFlagManager:
    """Manage boolean feature flags with optional per-environment overrides."""

    def __init__(self, defaults: Dict[str, bool] | None = None) -> None:
        self._flags: Dict[str, bool] = dict(defaults or {})

    def set_flag(self, name: str, enabled: bool) -> None:
        self._flags[name] = bool(enabled)

    def is_enabled(self, name: str, default: bool = False) -> bool:
        return self._flags.get(name, default)
