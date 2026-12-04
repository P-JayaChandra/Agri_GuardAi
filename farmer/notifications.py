"""Farmer notification inbox and read-status management."""

from typing import Dict, List


class NotificationInbox:
    """In-memory notification inbox for farmer alerts."""

    def __init__(self) -> None:
        self._inbox: Dict[str, List[Dict[str, object]]] = {}

    def push(self, farmer_id: str, title: str, message: str, severity: str = "info") -> None:
        self._inbox.setdefault(farmer_id, []).append(
            {"title": title, "message": message, "severity": severity, "read": False}
        )

    def unread(self, farmer_id: str) -> List[Dict[str, object]]:
        return [n for n in self._inbox.get(farmer_id, []) if not n["read"]]

    def mark_all_read(self, farmer_id: str) -> int:
        count = 0
        for n in self._inbox.get(farmer_id, []):
            if not n["read"]:
                n["read"] = True
                count += 1
        return count
