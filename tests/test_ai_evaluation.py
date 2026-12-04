"""Unit tests for AI evaluation metrics."""

import unittest

from ai.evaluation import binary_classification_metrics


class TestEvaluationMetrics(unittest.TestCase):
    def test_binary_metrics(self) -> None:
        metrics = binary_classification_metrics([1, 1, 0, 0], [1, 0, 0, 0])
        self.assertEqual(metrics["accuracy"], 0.75)
        self.assertEqual(metrics["precision"], 1.0)
        self.assertEqual(metrics["recall"], 0.5)
        self.assertAlmostEqual(metrics["f1"], 0.6667, places=4)


if __name__ == "__main__":
    unittest.main()
