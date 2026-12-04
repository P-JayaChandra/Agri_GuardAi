"""Farmer profile management."""

from typing import Dict, Optional


class FarmerProfileStore:
    """In-memory store for farmer profiles and preferred language."""

    def __init__(self) -> None:
        self._profiles: Dict[str, Dict[str, str]] = {}

    def upsert(self, farmer_id: str, name: str, district: str, language: str = "te") -> Dict[str, str]:
        profile = {
            "farmer_id": farmer_id,
            "name": name,
            "district": district,
            "language": language,
        }
        self._profiles[farmer_id] = profile
        return profile

    def get(self, farmer_id: str) -> Optional[Dict[str, str]]:
        return self._profiles.get(farmer_id)
