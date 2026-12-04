"""Expert credential registration and verification registry."""

from typing import Dict, List


class ExpertRegistry:
    """Manage agricultural expert profiles and verification status."""

    def __init__(self) -> None:
        self._experts: Dict[str, Dict[str, object]] = {}

    def register(self, expert_id: str, name: str, specialization: str) -> None:
        self._experts[expert_id] = {
            "expert_id": expert_id,
            "name": name,
            "specialization": specialization,
            "verified": False,
        }

    def verify(self, expert_id: str) -> None:
        if expert_id not in self._experts:
            raise KeyError(f"Expert {expert_id} not found")
        self._experts[expert_id]["verified"] = True

    def list_verified(self) -> List[Dict[str, object]]:
        return [e for e in self._experts.values() if e["verified"]]
