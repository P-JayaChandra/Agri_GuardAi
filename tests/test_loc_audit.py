"""Unit tests for the production LOC audit tool."""

import os
import tempfile
import unittest

from tools.loc_audit import scan_repository_loc


class TestLocAudit(unittest.TestCase):
    def test_separates_production_and_test_loc(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            with open(os.path.join(tmpdir, "app.py"), "w", encoding="utf-8") as f:
                f.write("def main():\n    return 1\n\n")
            os.makedirs(os.path.join(tmpdir, "tests"))
            with open(os.path.join(tmpdir, "tests", "test_app.py"), "w", encoding="utf-8") as f:
                f.write("def test_main():\n    assert True\n")

            report = scan_repository_loc(tmpdir)
            self.assertEqual(report["production_files"], 1)
            self.assertEqual(report["production_loc"], 2)
            self.assertEqual(report["test_files"], 1)
            self.assertEqual(report["test_loc"], 2)


if __name__ == "__main__":
    unittest.main()
