"""Farming activity log (sowing, spraying, fertilizing, harvesting)."""

from typing import Dict, List


class ActivityLog:
    """Record chronological farming activities per field."""

    def __init__(self) -> None:
        self._logs: Dict[str, List[Dict[str, str]]] = {}

    def log_activity(self, field_id: str, activity_type: str, notes: str = "") -> None:
        self._logs.setdefault(field_id, []).append(
            {"activity_type": activity_type, "notes": notes}
        )

    def get_activities(self, field_id: str) -> List[Dict[str, str]]:
        return list(self._logs.get(field_id, []))
