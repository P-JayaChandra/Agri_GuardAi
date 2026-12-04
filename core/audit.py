"""SQLite-backed audit logging service for AgriGuard AI."""

import json
import sqlite3
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional


class AuditLogger:
    """Persist and query structured audit events in SQLite."""

    def __init__(self, db_path: str) -> None:
        self.db_path = db_path
        self._init_schema()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path, timeout=5.0)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_schema(self) -> None:
        conn = self._connect()
        try:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS audit_logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT NOT NULL,
                    actor TEXT NOT NULL,
                    action TEXT NOT NULL,
                    resource TEXT NOT NULL,
                    status TEXT NOT NULL,
                    metadata TEXT NOT NULL
                )
                """
            )
            conn.commit()
        finally:
            conn.close()

    def record(
        self,
        actor: str,
        action: str,
        resource: str,
        status: str = "success",
        metadata: Optional[Dict[str, Any]] = None,
    ) -> int:
        """Record an audit event and return its row ID."""
        timestamp = datetime.now(timezone.utc).isoformat()
        payload = json.dumps(metadata or {}, default=str)
        conn = self._connect()
        try:
            cursor = conn.execute(
                """
                INSERT INTO audit_logs (timestamp, actor, action, resource, status, metadata)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (timestamp, actor, action, resource, status, payload),
            )
            conn.commit()
            return int(cursor.lastrowid)
        finally:
            conn.close()

    def query(
        self,
        actor: Optional[str] = None,
        action: Optional[str] = None,
        limit: int = 50,
    ) -> List[Dict[str, Any]]:
        """Query recent audit events with optional actor/action filters."""
        clauses: List[str] = []
        params: List[Any] = []
        if actor is not None:
            clauses.append("actor = ?")
            params.append(actor)
        if action is not None:
            clauses.append("action = ?")
            params.append(action)

        where_sql = f"WHERE {' AND '.join(clauses)}" if clauses else ""
        sql = (
            f"SELECT id, timestamp, actor, action, resource, status, metadata "
            f"FROM audit_logs {where_sql} ORDER BY id DESC LIMIT ?"
        )
        params.append(limit)

        conn = self._connect()
        try:
            rows = conn.execute(sql, params).fetchall()
            return [
                {
                    "id": row["id"],
                    "timestamp": row["timestamp"],
                    "actor": row["actor"],
                    "action": row["action"],
                    "resource": row["resource"],
                    "status": row["status"],
                    "metadata": json.loads(row["metadata"]),
                }
                for row in rows
            ]
        finally:
            conn.close()
