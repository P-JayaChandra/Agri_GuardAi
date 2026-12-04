"""Unit tests for quality-grade price adjustment."""

import unittest

from market.grade_pricing import adjust_price_for_grade


class TestGradePricing(unittest.TestCase):
    def test_grade_multipliers(self) -> None:
        self.assertEqual(adjust_price_for_grade(2000.0, "A"), 2240.0)
        self.assertEqual(adjust_price_for_grade(2000.0, "C"), 1700.0)


if __name__ == "__main__":
    unittest.main()
