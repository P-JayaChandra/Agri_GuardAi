"""Unit tests for AI explainability."""

import unittest

from ai.explainability import compute_feature_attributions


class TestExplainability(unittest.TestCase):
    def test_top_k_attributions_sum_correctly(self) -> None:
        drivers = compute_feature_attributions(
            {"lesion_ratio": 0.6, "humidity": 0.3, "yellowing": 0.1},
            top_k=2,
        )
        self.assertEqual(len(drivers), 2)
        self.assertEqual(drivers[0]["feature"], "lesion_ratio")
        self.assertEqual(drivers[0]["contribution_pct"], 60.0)


if __name__ == "__main__":
    unittest.main()
