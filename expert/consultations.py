"""Expert consultation request queue and scan review workflow."""

from typing import Dict, List


class ConsultationQueue:
    """Manage farmer-to-expert consultation requests and resolutions."""

    def __init__(self) -> None:
        self._requests: Dict[int, Dict[str, object]] = {}
        self._next_id = 1

    def submit_request(self, farmer_id: str, scan_id: str, notes: str = "") -> int:
        req_id = self._next_id
        self._next_id += 1
        self._requests[req_id] = {
            "id": req_id,
            "farmer_id": farmer_id,
            "scan_id": scan_id,
            "notes": notes,
            "status": "pending",
            "recommendation": None,
        }
        return req_id

    def resolve_request(self, req_id: int, expert_id: str, recommendation: str) -> Dict[str, object]:
        if req_id not in self._requests:
            raise KeyError(f"Consultation {req_id} not found")
        req = self._requests[req_id]
        req["status"] = "resolved"
        req["expert_id"] = expert_id
        req["recommendation"] = recommendation
        return req

    def list_pending(self) -> List[Dict[str, object]]:
        return [r for r in self._requests.values() if r["status"] == "pending"]
