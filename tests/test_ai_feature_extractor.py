"""Unit tests for leaf color-ratio feature extractor."""

import unittest

from ai.feature_extractor import extract_color_ratios


class TestFeatureExtractor(unittest.TestCase):
    def test_extract_color_ratios(self) -> None:
        pixels = [(0.1, 0.8, 0.1), (0.8, 0.8, 0.1), (0.7, 0.2, 0.1)]
        ratios = extract_color_ratios(pixels)
        self.assertAlmostEqual(ratios["green_ratio"], 0.3333, places=4)
        self.assertAlmostEqual(ratios["yellow_ratio"], 0.3333, places=4)
        self.assertAlmostEqual(ratios["brown_ratio"], 0.3333, places=4)


if __name__ == "__main__":
    unittest.main()
