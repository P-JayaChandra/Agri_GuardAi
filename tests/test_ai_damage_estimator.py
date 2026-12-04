"""Unit tests for crop damage estimator."""

import unittest

from ai.damage_estimator import estimate_crop_damage


class TestDamageEstimator(unittest.TestCase):
    def test_severe_damage_claim_eligible(self) -> None:
        res = estimate_crop_damage(60.0, 50.0)
        self.assertEqual(res["tier"], "severe")
        self.assertTrue(res["claim_eligible"])


if __name__ == "__main__":
    unittest.main()
