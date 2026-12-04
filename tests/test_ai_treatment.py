"""Unit tests for AI treatment recommender."""

import unittest

from ai.treatment import recommend_treatment


class TestTreatmentRecommender(unittest.TestCase):
    def test_known_and_unknown_diseases(self) -> None:
        blight = recommend_treatment("late_blight")
        self.assertIn("copper", blight["organic"].lower())
        unknown = recommend_treatment("mystery_rot")
        self.assertIn("expert", unknown["organic"].lower())


if __name__ == "__main__":
    unittest.main()
