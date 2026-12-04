"""Unit tests for dynamic crop risk thresholds."""

import unittest

from risk.thresholds import classify_with_crop_threshold


class TestRiskThresholds(unittest.TestCase):
    def test_crop_specific_thresholds(self) -> None:
        self.assertEqual(classify_with_crop_threshold("tomato", 56.0), "high")
        self.assertEqual(classify_with_crop_threshold("cotton", 56.0), "moderate")


if __name__ == "__main__":
    unittest.main()
