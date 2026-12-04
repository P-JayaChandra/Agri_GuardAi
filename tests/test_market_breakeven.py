"""Unit tests for break-even price calculator."""

import unittest

from market.breakeven import calculate_breakeven_price


class TestBreakeven(unittest.TestCase):
    def test_breakeven_price(self) -> None:
        self.assertEqual(calculate_breakeven_price(40000.0, 20.0), 2000.0)


if __name__ == "__main__":
    unittest.main()
