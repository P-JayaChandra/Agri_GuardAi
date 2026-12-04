"""Unit tests for irrigation scheduler."""

import unittest

from irrigation.scheduler import recommend_irrigation_schedule


class TestIrrigationScheduler(unittest.TestCase):
    def test_urgent_irrigation_at_wilting_point(self) -> None:
        res = recommend_irrigation_schedule(soil_moisture_pct=14.0)
        self.assertTrue(res["irrigate_now"])
        self.assertEqual(res["priority"], "urgent")

    def test_no_irrigation_when_moist(self) -> None:
        res = recommend_irrigation_schedule(soil_moisture_pct=35.0)
        self.assertFalse(res["irrigate_now"])
        self.assertEqual(res["priority"], "none")


if __name__ == "__main__":
    unittest.main()
