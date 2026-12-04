"""Unit tests for crop rotation recommender."""

import unittest

from ai.crop_rotation import recommend_next_crop


class TestCropRotation(unittest.TestCase):
    def test_recommend_next_crop(self) -> None:
        self.assertIn("green_gram", recommend_next_crop("paddy"))
        self.assertIn("legume_cover_crop", recommend_next_crop("unknown"))


if __name__ == "__main__":
    unittest.main()
