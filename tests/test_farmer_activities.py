"""Unit tests for farming activity log."""

import unittest

from farmer.activities import ActivityLog


class TestActivityLog(unittest.TestCase):
    def test_log_and_get_activities(self) -> None:
        log = ActivityLog()
        log.log_activity("field-1", "spraying", "Applied neem oil")
        items = log.get_activities("field-1")
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["activity_type"], "spraying")


if __name__ == "__main__":
    unittest.main()
