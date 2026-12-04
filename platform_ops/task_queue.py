"""In-memory background task queue for asynchronous job execution."""

from collections import deque
from typing import Any, Callable, Deque, Dict, Tuple


class BackgroundTaskQueue:
    """FIFO task queue for deferred agricultural analytics jobs."""

    def __init__(self) -> None:
        self._queue: Deque[Tuple[str, Callable[..., Any], tuple, dict]] = deque()

    def enqueue(self, name: str, fn: Callable[..., Any], *args: Any, **kwargs: Any) -> None:
        self._queue.append((name, fn, args, kwargs))

    def process_next(self) -> Dict[str, Any]:
        if not self._queue:
            raise IndexError("Task queue is empty")
        name, fn, args, kwargs = self._queue.popleft()
        result = fn(*args, **kwargs)
        return {"task": name, "status": "completed", "result": result}

    def pending_count(self) -> int:
        return len(self._queue)
