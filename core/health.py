"""Health-check service for AgriGuard AI."""

import sqlite3
from datetime import datetime, timezone
from typing import Any, Callable, Dict, Optional


def check_sqlite_health(db_path: str) -> Dict[str, Any]:
    """Verify SQLite database connectivity with a lightweight query."""
    conn: Optional[sqlite3.Connection] = None
    try:
        conn = sqlite3.connect(db_path, timeout=2.0)
        conn.execute("SELECT 1").fetchone()
        return {"status": "healthy", "db_path": db_path}
    except sqlite3.Error as exc:
        return {"status": "unhealthy", "db_path": db_path, "error": str(exc)}
    finally:
        if conn is not None:
            conn.close()


def build_health_report(
    db_path: Optional[str] = None,
    extra_checks: Optional[Dict[str, Callable[[], Dict[str, Any]]]] = None,
) -> Dict[str, Any]:
    """Aggregate component health checks into a single status report."""
    components: Dict[str, Any] = {}
    overall_healthy = True

    if db_path is not None:
        db_status = check_sqlite_health(db_path)
        components["database"] = db_status
        if db_status.get("status") != "healthy":
            overall_healthy = False

    if extra_checks:
        for name, check_fn in extra_checks.items():
            try:
                result = check_fn()
            except Exception as exc:  # pragma: no cover - defensive guard
                result = {"status": "unhealthy", "error": str(exc)}
            components[name] = result
            if result.get("status") != "healthy":
                overall_healthy = False

    return {
        "status": "healthy" if overall_healthy else "degraded",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "components": components,
    }
