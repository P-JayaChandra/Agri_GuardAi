"""Unit tests for graceful shutdown hook registry."""

import unittest

from platform_ops.shutdown import ShutdownRegistry


class TestShutdownRegistry(unittest.TestCase):
    def test_lifo_execution_order(self) -> None:
        order: list[str] = []
        reg = ShutdownRegistry()
        reg.register(lambda: order.append("first"))
        reg.register(lambda: order.append("second"))
        self.assertEqual(reg.run_all(), 2)
        self.assertEqual(order, ["second", "first"])


if __name__ == "__main__":
    unittest.main()
