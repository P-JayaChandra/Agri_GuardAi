"""Harvest yield recording and productivity per hectare."""

from typing import Dict, List


class YieldRegistry:
    """Record harvest yields and compute average yield per hectare."""

    def __init__(self) -> None:
        self._records: Dict[str, List[Dict[str, object]]] = {}

    def record_harvest(self, farmer_id: str, crop: str, quintals: float, area_hectares: float) -> Dict[str, object]:
        if quintals < 0 or area_hectares <= 0:
            raise ValueError("Invalid quintals or area_hectares")
        entry = {
            "crop": crop,
            "quintals": quintals,
            "area_hectares": area_hectares,
            "yield_per_ha": round(quintals / area_hectares, 2),
        }
        self._records.setdefault(farmer_id, []).append(entry)
        return entry

    def get_records(self, farmer_id: str) -> List[Dict[str, object]]:
        return list(self._records.get(farmer_id, []))
