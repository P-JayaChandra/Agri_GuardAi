"""Unit tests for NPK fertilizer dosage calculator."""

import unittest

from soil.fertilizer import calculate_fertilizer_dosage


class TestSoilFertilizer(unittest.TestCase):
    def test_fertilizer_dosage(self) -> None:
        dosage = calculate_fertilizer_dosage(120.0, 60.0, 40.0, 80.0, 65.0, 20.0, area_hectares=2.0)
        self.assertEqual(dosage, {"nitrogen_kg": 80.0, "phosphorus_kg": 0.0, "potassium_kg": 40.0})


if __name__ == "__main__":
    unittest.main()
