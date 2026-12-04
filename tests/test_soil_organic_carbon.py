"""Unit tests for soil organic carbon classification."""

import unittest

from soil.organic_carbon import classify_organic_carbon


class TestSoilOrganicCarbon(unittest.TestCase):
    def test_soc_ratings(self) -> None:
        self.assertEqual(classify_organic_carbon(0.85)["rating"], "high")
        self.assertTrue(classify_organic_carbon(0.35)["compost_recommended"])


if __name__ == "__main__":
    unittest.main()
