"""Circuit breaker pattern for resilient external weather/market API calls."""

import time
from typing import Any, Callable


class CircuitBreakerOpenError(RuntimeError):
    """Raised when a circuit breaker is open."""


class CircuitBreaker:
    """Simple state-machine circuit breaker (closed -> open -> half-open)."""

    def __init__(
        self,
        failure_threshold: int = 3,
        recovery_seconds: float = 30.0,
        clock: Callable[[], float] = time.monotonic,
    ) -> None:
        self.failure_threshold = failure_threshold
        self.recovery_seconds = recovery_seconds
        self._clock = clock
        self._failures = 0
        self._opened_at: float | None = None

    @property
    def state(self) -> str:
        if self._opened_at is None:
            return "closed"
        if (self._clock() - self._opened_at) >= self.recovery_seconds:
            return "half_open"
        return "open"

    def call(self, fn: Callable[..., Any], *args: Any, **kwargs: Any) -> Any:
        if self.state == "open":
            raise CircuitBreakerOpenError("Circuit breaker is open")
        try:
            result = fn(*args, **kwargs)
            self._failures = 0
            self._opened_at = None
            return result
        except Exception:
            self._failures += 1
            if self._failures >= self.failure_threshold:
                self._opened_at = self._clock()
            raise
