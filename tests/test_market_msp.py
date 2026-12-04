"""Unit tests for MSP comparator."""

import unittest

from market.msp import compare_with_msp


class TestMSPComparator(unittest.TestCase):
    def test_above_and_below_msp(self) -> None:
        above = compare_with_msp(2400.0, 2200.0)
        self.assertTrue(above["above_msp"])
        self.assertEqual(above["difference"], 200.0)

        below = compare_with_msp(2000.0, 2200.0)
        self.assertFalse(below["above_msp"])


if __name__ == "__main__":
    unittest.main()
