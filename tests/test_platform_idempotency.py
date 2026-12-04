"""Unit tests for idempotency key store."""

import unittest

from platform_ops.idempotency import IdempotencyStore


class TestIdempotencyStore(unittest.TestCase):
    def test_save_and_replay(self) -> None:
        store = IdempotencyStore()
        self.assertIsNone(store.get("req-1"))
        store.save("req-1", {"status": "created", "id": 42})
        self.assertEqual(store.get("req-1")["id"], 42)


if __name__ == "__main__":
    unittest.main()
