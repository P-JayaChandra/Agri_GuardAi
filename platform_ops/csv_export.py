"""CSV export helper for farmer yield, expense, and audit reports."""

import csv
import io
from typing import Any, Dict, Sequence


def dicts_to_csv(rows: Sequence[Dict[str, Any]], fieldnames: Sequence[str] | None = None) -> str:
    """Serialize a sequence of dictionaries into a CSV string."""
    if not rows:
        return ""
    cols = list(fieldnames) if fieldnames is not None else list(rows[0].keys())
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=cols, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue()
