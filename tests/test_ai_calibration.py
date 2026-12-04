"""Unit tests for AI confidence calibration."""

import unittest

from ai.calibration import evaluate_uncertainty, temperature_scale_logits


class TestCalibration(unittest.TestCase):
    def test_temperature_scaling_sums_to_one(self) -> None:
        probs = temperature_scale_logits([2.0, 1.0, 0.1], temperature=1.5)
        self.assertAlmostEqual(sum(probs), 1.0, places=3)

    def test_uncertainty_flagging(self) -> None:
        self.assertTrue(evaluate_uncertainty([0.45, 0.35, 0.20], threshold=0.6)["needs_expert_review"])
        self.assertFalse(evaluate_uncertainty([0.85, 0.10, 0.05], threshold=0.6)["needs_expert_review"])


if __name__ == "__main__":
    unittest.main()
