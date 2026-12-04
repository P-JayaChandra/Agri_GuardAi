"""Unit tests for AI plant stress detector."""

import unittest

from ai.stress_detector import detect_plant_stress


class TestStressDetector(unittest.TestCase):
    def test_no_stress(self) -> None:
        res = detect_plant_stress(0.1, 45.0, 28.0)
        self.assertFalse(res["stressed"])
        self.assertEqual(res["severity"], "none")

    def test_combined_water_and_heat_stress(self) -> None:
        res = detect_plant_stress(0.5, 15.0, 38.0)
        self.assertTrue(res["stressed"])
        self.assertEqual(res["severity"], "high")
        self.assertEqual(res["stress_types"], ["water_deficit_stress", "heat_stress"])


if __name__ == "__main__":
    unittest.main()
