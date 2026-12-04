"""Unit tests for farmer notification inbox."""

import unittest

from farmer.notifications import NotificationInbox


class TestNotificationInbox(unittest.TestCase):
    def test_push_unread_and_mark_read(self) -> None:
        inbox = NotificationInbox()
        inbox.push("f1", "Rain Alert", "Heavy rain expected", severity="critical")
        self.assertEqual(len(inbox.unread("f1")), 1)
        self.assertEqual(inbox.mark_all_read("f1"), 1)
        self.assertEqual(len(inbox.unread("f1")), 0)


if __name__ == "__main__":
    unittest.main()
