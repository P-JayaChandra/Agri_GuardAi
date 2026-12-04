"""Unit tests for solar radiation adequacy estimator."""

import unittest

from weather.solar import assess_solar_adequacy


class TestWeatherSolar(unittest.TestCase):
    def test_solar_adequacy_levels(self) -> None:
        self.assertEqual(assess_solar_adequacy(8.0, 10.0)["light_status"], "optimal")
        self.assertEqual(assess_solar_adequacy(3.0, 80.0)["light_status"], "low_light")


if __name__ == "__main__":
    unittest.main()
