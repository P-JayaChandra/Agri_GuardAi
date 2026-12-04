"""Unit tests for AI nutrient deficiency detector."""

import unittest

from ai.nutrient_detector import detect_nutrient_deficiency


class TestNutrientDetector(unittest.TestCase):
    def test_balanced_nutrients(self) -> None:
        res = detect_nutrient_deficiency(0.05, 0.02, 0.01)
        self.assertEqual(res["status"], "balanced")
        self.assertEqual(res["deficiencies"], [])

    def test_multiple_deficiencies(self) -> None:
        res = detect_nutrient_deficiency(0.35, 0.25, 0.05)
        self.assertEqual(res["status"], "deficient")
        self.assertEqual(res["deficiencies"], ["nitrogen_deficiency", "phosphorus_deficiency"])


if __name__ == "__main__":
    unittest.main()
