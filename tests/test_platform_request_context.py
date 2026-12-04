"""Unit tests for request-ID correlation context."""

import unittest

from platform_ops.request_context import get_request_id, set_request_id


class TestRequestContext(unittest.TestCase):
    def test_set_and_get_request_id(self) -> None:
        rid = set_request_id("req-abc123")
        self.assertEqual(rid, "req-abc123")
        self.assertEqual(get_request_id(), "req-abc123")

        auto_rid = set_request_id()
        self.assertEqual(len(auto_rid), 12)


if __name__ == "__main__":
    unittest.main()
