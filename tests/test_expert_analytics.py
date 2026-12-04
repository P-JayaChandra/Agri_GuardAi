"""Unit tests for expert performance analytics."""

import unittest

from expert.analytics import compute_expert_metrics


class TestExpertAnalytics(unittest.TestCase):
    def test_compute_expert_metrics(self) -> None:
        metrics = compute_expert_metrics([15.0, 25.0, 20.0], [5.0, 4.0, 5.0])
        self.assertEqual(metrics["cases_handled"], 3)
        self.assertEqual(metrics["avg_response_minutes"], 20.0)
        self.assertEqual(metrics["avg_rating"], 4.67)


if __name__ == "__main__":
    unittest.main()
