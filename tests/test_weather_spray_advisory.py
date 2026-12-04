"""Unit tests for weather spray safety advisory."""

import unittest

from weather.spray_advisory import check_spray_safety


class TestSprayAdvisory(unittest.TestCase):
    def test_spray_safety_conditions(self) -> None:
        self.assertTrue(check_spray_safety(8.0, 10.0)["safe"])
        self.assertEqual(check_spray_safety(22.0, 10.0)["reason"], "high_wind_drift")
        self.assertEqual(check_spray_safety(8.0, 60.0)["reason"], "rain_washout_risk")


if __name__ == "__main__":
    unittest.main()
