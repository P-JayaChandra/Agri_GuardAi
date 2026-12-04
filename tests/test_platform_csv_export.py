"""Unit tests for CSV export helper."""

import unittest

from platform_ops.csv_export import dicts_to_csv


class TestCSVExport(unittest.TestCase):
    def test_dicts_to_csv(self) -> None:
        out = dicts_to_csv([{"crop": "paddy", "yield": 25.0}])
        self.assertEqual(out, "crop,yield\npaddy,25.0\n")


if __name__ == "__main__":
    unittest.main()
