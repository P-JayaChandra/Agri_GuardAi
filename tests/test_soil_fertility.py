"""Unit tests for soil fertility scoring."""

import unittest

from soil.fertility import score_soil_fertility


class TestSoilFertility(unittest.TestCase):
    def test_high_fertility_soil(self) -> None:
        res = score_soil_fertility(ph=6.8, nitrogen_kg_ha=280.0, phosphorus_kg_ha=25.0, potassium_kg_ha=280.0)
        self.assertEqual(res["rating"], "high")
        self.assertEqual(res["fertility_score"], 100.0)

    def test_low_fertility_soil(self) -> None:
        res = score_soil_fertility(ph=4.5, nitrogen_kg_ha=40.0, phosphorus_kg_ha=5.0, potassium_kg_ha=50.0)
        self.assertEqual(res["rating"], "low")


if __name__ == "__main__":
    unittest.main()
