"""Unit tests for SQLite schema migration runner."""

import os
import tempfile
import unittest

from platform_ops.migrations import apply_migrations


class TestMigrations(unittest.TestCase):
    def test_idempotent_migrations(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, "mig.db")
            migrations = [(1, "CREATE TABLE t1 (id INTEGER PRIMARY KEY);")]
            self.assertEqual(apply_migrations(db_path, migrations), [1])
            self.assertEqual(apply_migrations(db_path, migrations), [])


if __name__ == "__main__":
    unittest.main()
