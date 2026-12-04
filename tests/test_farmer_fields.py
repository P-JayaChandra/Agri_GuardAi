"""Unit tests for farmer field management."""

import unittest

from farmer.fields import FieldRegistry


class TestFieldRegistry(unittest.TestCase):
    def test_add_and_list_fields(self) -> None:
        reg = FieldRegistry()
        reg.add_field("f1", "North Plot", "paddy", 2.5)
        fields = reg.list_fields("f1")
        self.assertEqual(len(fields), 1)
        self.assertEqual(fields[0]["crop"], "paddy")


if __name__ == "__main__":
    unittest.main()
