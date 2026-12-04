"""Unit tests for SQLite backup utility."""

import os
import sqlite3
import tempfile
import unittest

from platform_ops.backup import backup_sqlite_db


class TestDatabaseBackup(unittest.TestCase):
    def test_backup_preserves_data(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            src = os.path.join(tmpdir, "src.db")
            dst = os.path.join(tmpdir, "backups", "dst.db")
            conn = sqlite3.connect(src)
            conn.execute("CREATE TABLE items (id INTEGER PRIMARY KEY, name TEXT)")
            conn.execute("INSERT INTO items (name) VALUES ('paddy')")
            conn.commit()
            conn.close()

            backup_sqlite_db(src, dst)
            check = sqlite3.connect(dst)
            row = check.execute("SELECT name FROM items").fetchone()
            check.close()
            self.assertEqual(row[0], "paddy")


if __name__ == "__main__":
    unittest.main()
