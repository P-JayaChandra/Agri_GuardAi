"""Unit tests for soil-to-crop suitability."""

import unittest

from soil.suitability import recommend_suitable_crops


class TestSoilSuitability(unittest.TestCase):
    def test_recommend_suitable_crops(self) -> None:
        crops = recommend_suitable_crops(ph=6.5, soil_moisture_pct=55.0)
        self.assertIn("paddy", crops)
        self.assertIn("wheat", crops)

    def test_dry_alkaline_soil_limits_paddy(self) -> None:
        crops = recommend_suitable_crops(ph=7.8, soil_moisture_pct=26.0)
        self.assertNotIn("paddy", crops)
        self.assertIn("cotton", crops)


if __name__ == "__main__":
    unittest.main()
