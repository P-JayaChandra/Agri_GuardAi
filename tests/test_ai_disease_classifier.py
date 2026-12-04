"""Unit tests for crop disease classification."""

import unittest

from ai.disease_classifier import classify_leaf_disease


class TestDiseaseClassifier(unittest.TestCase):
    def test_healthy_classification(self) -> None:
        res = classify_leaf_disease(lesion_ratio=0.01, yellowing_index=0.02, humidity_pct=50.0)
        self.assertEqual(res["disease"], "healthy")
        self.assertEqual(res["severity"], "none")

    def test_late_blight_high_severity(self) -> None:
        res = classify_leaf_disease(lesion_ratio=0.35, yellowing_index=0.2, humidity_pct=85.0)
        self.assertEqual(res["disease"], "late_blight")
        self.assertEqual(res["severity"], "high")


if __name__ == "__main__":
    unittest.main()
