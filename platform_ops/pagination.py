"""API pagination helper for list endpoints."""

from typing import Dict, List, Sequence, TypeVar

T = TypeVar("T")


def paginate(items: Sequence[T], page: int = 1, page_size: int = 20) -> Dict[str, object]:
    """Slice `items` into a paginated response envelope."""
    if page < 1 or page_size < 1:
        raise ValueError("page and page_size must be >= 1")
    total = len(items)
    start = (page - 1) * page_size
    end = start + page_size
    return {
        "items": list(items[start:end]),
        "page": page,
        "page_size": page_size,
        "total": total,
        "has_next": end < total,
    }
