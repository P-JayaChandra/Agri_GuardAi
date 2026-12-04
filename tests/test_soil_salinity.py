"""Unit tests for soil salinity assessment."""

import unittest

from soil.salinity import assess_soil_salinity


class TestSoilSalinity(unittest.TestCase):
    def test_salinity_levels(self) -> None:
        self.assertEqual(assess_soil_salinity(4.5)["salinity_level"], "high")
        self.assertFalse(assess_soil_salinity(1.2)["leaching_recommended"])


if __name__ == "__main__":
    unittest.main()
