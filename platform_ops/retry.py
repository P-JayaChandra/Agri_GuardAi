"""Retry helper with configurable max attempts for transient failures."""

from typing import Any, Callable, Tuple, Type


def retry_call(
    fn: Callable[..., Any],
    *args: Any,
    max_attempts: int = 3,
    retry_on: Tuple[Type[BaseException], ...] = (Exception,),
    **kwargs: Any,
) -> Any:
    """Invoke `fn` up to `max_attempts` times on transient `retry_on` errors."""
    if max_attempts < 1:
        raise ValueError("max_attempts must be >= 1")
    last_exc: BaseException | None = None
    for _ in range(max_attempts):
        try:
            return fn(*args, **kwargs)
        except retry_on as exc:
            last_exc = exc
    assert last_exc is not None
    raise last_exc
