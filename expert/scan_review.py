"""Expert review workflow for low-confidence AI crop scans."""

from typing import Dict, List


class ScanReviewLog:
    """Record expert overrides and confirmations of AI scan diagnoses."""

    def __init__(self) -> None:
        self._reviews: List[Dict[str, object]] = []

    def record_review(
        self,
        scan_id: str,
        expert_id: str,
        ai_label: str,
        expert_label: str,
    ) -> Dict[str, object]:
        entry = {
            "scan_id": scan_id,
            "expert_id": expert_id,
            "ai_label": ai_label,
            "expert_label": expert_label,
            "agreed": ai_label == expert_label,
        }
        self._reviews.append(entry)
        return entry

    def agreement_rate(self) -> float:
        if not self._reviews:
            return 0.0
        agreed = sum(1 for r in self._reviews if r["agreed"])
        return round(agreed / len(self._reviews), 4)
