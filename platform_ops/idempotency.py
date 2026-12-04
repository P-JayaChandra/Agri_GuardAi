"""Idempotency key store to prevent duplicate mutation requests."""

from typing import Any, Dict, Optional


class IdempotencyStore:
    """Store and replay responses for idempotency keys."""

    def __init__(self) -> None:
        self._responses: Dict[str, Any] = {}

    def get(self, key: str) -> Optional[Any]:
        return self._responses.get(key)

    def save(self, key: str, response: Any) -> None:
        self._responses[key] = response
