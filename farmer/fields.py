"""Farmer profile and field registry."""

from typing import Dict, List


class FieldRegistry:
    """Manage farmer fields and crop assignments."""

    def __init__(self) -> None:
        self._fields: Dict[str, List[Dict[str, object]]] = {}

    def add_field(self, farmer_id: str, field_name: str, crop: str, area_hectares: float) -> Dict[str, object]:
        if area_hectares <= 0:
            raise ValueError("area_hectares must be positive")
        entry = {"field_name": field_name, "crop": crop, "area_hectares": area_hectares}
        self._fields.setdefault(farmer_id, []).append(entry)
        return entry

    def list_fields(self, farmer_id: str) -> List[Dict[str, object]]:
        return list(self._fields.get(farmer_id, []))
