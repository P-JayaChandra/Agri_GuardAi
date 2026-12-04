"""Unit tests for AI leaf segmentation."""

import unittest

from ai.segmentation import excess_green_index, segment_leaf_pixels


class TestLeafSegmentation(unittest.TestCase):
    def test_excess_green_index(self) -> None:
        self.assertGreater(excess_green_index(0.1, 0.8, 0.1), 0.5)
        self.assertLess(excess_green_index(0.8, 0.2, 0.1), 0.0)

    def test_segment_leaf_pixels(self) -> None:
        pixels = [(0.1, 0.8, 0.1), (0.1, 0.7, 0.1), (0.8, 0.2, 0.1)]
        result = segment_leaf_pixels(pixels)
        self.assertEqual(result["total_pixels"], 3)
        self.assertEqual(result["vegetation_pixels"], 2)
        self.assertEqual(result["mask"], [True, True, False])


if __name__ == "__main__":
    unittest.main()
