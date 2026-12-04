"""Lightweight SQLite schema migration runner."""

import sqlite3
from typing import List, Tuple


def apply_migrations(db_path: str, migrations: List[Tuple[int, str]]) -> List[int]:
    """Apply pending (version, sql) migrations idempotently and return applied versions."""
    conn = sqlite3.connect(db_path)
    applied_now: List[int] = []
    try:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS schema_migrations (version INTEGER PRIMARY KEY)"
        )
        existing = {
            row[0] for row in conn.execute("SELECT version FROM schema_migrations").fetchall()
        }
        for version, sql in sorted(migrations, key=lambda m: m[0]):
            if version not in existing:
                conn.executescript(sql)
                conn.execute("INSERT INTO schema_migrations (version) VALUES (?)", (version,))
                applied_now.append(version)
        conn.commit()
        return applied_now
    finally:
        conn.close()
