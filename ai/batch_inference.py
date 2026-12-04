"""Batch inference helper for processing multiple field scans."""

from typing import Callable, Iterable, List, TypeVar

T = TypeVar("T")
R = TypeVar("R")


def run_batch_inference(items: Iterable[T], predictor: Callable[[T], R], batch_size: int = 16) -> List[R]:
    """Run `predictor` over `items` in bounded batches."""
    if batch_size <= 0:
        raise ValueError("batch_size must be positive")
    item_list = list(items)
    results: List[R] = []
    for idx in range(0, len(item_list), batch_size):
        chunk = item_list[idx : idx + batch_size]
        results.extend(predictor(item) for item in chunk)
    return results
