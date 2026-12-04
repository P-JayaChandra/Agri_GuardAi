"""In-memory conversation context and farmer question history."""

from collections import deque
from typing import Deque, Dict, List


class ConversationHistory:
    """Bounded per-farmer conversation history."""

    def __init__(self, max_turns: int = 10) -> None:
        if max_turns <= 0:
            raise ValueError("max_turns must be positive")
        self.max_turns = max_turns
        self._sessions: Dict[str, Deque[Dict[str, str]]] = {}

    def add_turn(self, farmer_id: str, query: str, response: str) -> None:
        """Append a query/response turn for `farmer_id`."""
        history = self._sessions.setdefault(farmer_id, deque(maxlen=self.max_turns))
        history.append({"query": query, "response": response})

    def get_history(self, farmer_id: str) -> List[Dict[str, str]]:
        """Return recent turns for `farmer_id`."""
        return list(self._sessions.get(farmer_id, ()))
