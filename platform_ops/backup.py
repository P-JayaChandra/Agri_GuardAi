"""SQLite online backup utility for AgriGuard AI."""

import sqlite3
from pathlib import Path


def backup_sqlite_db(source_path: str, dest_path: str) -> str:
    """Create a consistent SQLite backup using sqlite3.Connection.backup."""
    Path(dest_path).parent.mkdir(parents=True, exist_ok=True)
    src = sqlite3.connect(source_path)
    dst = sqlite3.connect(dest_path)
    try:
        src.backup(dst)
        return dest_path
    finally:
        dst.close()
        src.close()
