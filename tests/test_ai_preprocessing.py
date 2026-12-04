"""Unit tests for AI image preprocessing."""

import unittest

from ai.preprocessing import compute_channel_stats, normalize_rgb_pixels


class TestImagePreprocessing(unittest.TestCase):
    def test_normalize_and_stats(self) -> None:
        norm = normalize_rgb_pixels([(255, 0, 0), (0, 255, 0)])
        self.assertEqual(norm, [(1.0, 0.0, 0.0), (0.0, 1.0, 0.0)])
        stats = compute_channel_stats(norm)
        self.assertEqual(stats, {"mean_r": 0.5, "mean_g": 0.5, "mean_b": 0.0})

    def test_invalid_rgb_raises(self) -> None:
        with self.assertRaises(ValueError):
            normalize_rgb_pixels([(300, 0, 0)])


if __name__ == "__main__":
    unittest.main()
