"""In-memory application counters and latency metrics collector."""

import threading
from typing import Dict, List


class MetricsCollector:
    """Thread-safe counter and latency tracker."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._counters: Dict[str, int] = {}
        self._latencies_ms: Dict[str, List[float]] = {}

    def increment(self, name: str, value: int = 1) -> int:
        with self._lock:
            self._counters[name] = self._counters.get(name, 0) + value
            return self._counters[name]

    def observe_latency(self, name: str, duration_ms: float) -> None:
        with self._lock:
            self._latencies_ms.setdefault(name, []).append(duration_ms)

    def snapshot(self) -> Dict[str, object]:
        with self._lock:
            avg_latencies = {
                k: round(sum(v) / len(v), 2)
                for k, v in self._latencies_ms.items()
                if v
            }
            return {"counters": dict(self._counters), "avg_latency_ms": avg_latencies}
