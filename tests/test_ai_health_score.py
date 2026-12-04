"""Unit tests for crop health index."""

import unittest

from ai.health_score import compute_crop_health_index


class TestCropHealthIndex(unittest.TestCase):
    def test_healthy_and_critical_scores(self) -> None:
        self.assertEqual(compute_crop_health_index(0.9, 0.02)["status"], "healthy")
        self.assertEqual(compute_crop_health_index(0.4, 0.3, stress_penalty=10.0)["status"], "critical")


if __name__ == "__main__":
    unittest.main()
