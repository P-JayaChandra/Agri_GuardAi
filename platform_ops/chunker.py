"""Memory-friendly iterable chunker for bulk DB and API operations."""

from typing import Iterable, Iterator, List, TypeVar

T = TypeVar("T")


def iter_chunks(items: Iterable[T], size: int = 100) -> Iterator[List[T]]:
    """Yield lists of up to `size` items from `items`."""
    if size < 1:
        raise ValueError("size must be >= 1")
    batch: List[T] = []
    for item in items:
        batch.append(item)
        if len(batch) >= size:
            yield batch
            batch = []
    if batch:
        yield batch
