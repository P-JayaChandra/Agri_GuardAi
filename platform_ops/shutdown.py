"""Graceful shutdown hook registry for closing DBs, caches, and workers."""

from typing import Callable, List


class ShutdownRegistry:
    """Execute registered cleanup callbacks in LIFO order."""

    def __init__(self) -> None:
        self._hooks: List[Callable[[], None]] = []

    def register(self, hook: Callable[[], None]) -> None:
        self._hooks.append(hook)

    def run_all(self) -> int:
        executed = 0
        for hook in reversed(self._hooks):
            hook()
            executed += 1
        return executed
