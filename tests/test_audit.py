"""Unit tests for the SQLite-backed AuditLogger."""

import os
import tempfile
import unittest

from core.audit import AuditLogger


class TestAuditLogger(unittest.TestCase):
    def test_record_and_query_events(self) -> None:
        with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as tmp:
            db_path = tmp.name
        try:
            audit = AuditLogger(db_path)
            row_id = audit.record(
                actor="farmer:101",
                action="scan.submit",
                resource="field:12",
                status="success",
                metadata={"crop": "paddy"},
            )
            self.assertGreater(row_id, 0)

            events = audit.query(actor="farmer:101")
            self.assertEqual(len(events), 1)
            self.assertEqual(events[0]["action"], "scan.submit")
            self.assertEqual(events[0]["metadata"], {"crop": "paddy"})
        finally:
            if os.path.exists(db_path):
                os.remove(db_path)


if __name__ == "__main__":
    unittest.main()
