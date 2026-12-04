"""Crop lifecycle stage tracking from sowing to harvest."""

from typing import Dict


_STAGES = ("sowing", "vegetative", "flowering", "ripening", "harvested")


class CropLifecycleTracker:
    """Track crop growth stages per field."""

    def __init__(self) -> None:
        self._stages: Dict[str, str] = {}

    def set_stage(self, field_id: str, stage: str) -> str:
        if stage not in _STAGES:
            raise ValueError(f"Invalid stage '{stage}'. Must be one of {_STAGES}")
        self._stages[field_id] = stage
        return stage

    def get_stage(self, field_id: str) -> str:
        return self._stages.get(field_id, "unplanted")
