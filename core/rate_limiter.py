"""Thread-safe sliding-window rate limiter for AgriGuard AI."""

import threading
import time
from collections import deque
from typing import Callable, Deque, Dict, Tuple


class RateLimiter:
    """In-memory sliding-window rate limiter keyed by client identifier."""

    def __init__(
        self,
        max_requests: int = 60,
        window_seconds: float = 60.0,
        clock: Callable[[], float] = time.monotonic,
    ) -> None:
        if max_requests <= 0:
            raise ValueError("max_requests must be positive")
        if window_seconds <= 0:
            raise ValueError("window_seconds must be positive")
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self._clock = clock
        self._lock = threading.Lock()
        self._requests: Dict[str, Deque[float]] = {}

    def allow(self, key: str) -> Tuple[bool, int]:
        """Check if a request for `key` is allowed; returns (allowed, remaining)."""
        now = self._clock()
        cutoff = now - self.window_seconds

        with self._lock:
            timestamps = self._requests.setdefault(key, deque())
            while timestamps and timestamps[0] <= cutoff:
                timestamps.popleft()

            if len(timestamps) >= self.max_requests:
                return False, 0

            timestamps.append(now)
            remaining = self.max_requests - len(timestamps)
            return True, remaining

    def reset(self, key: str) -> None:
        """Clear recorded request timestamps for `key`."""
        with self._lock:
            self._requests.pop(key, None)
