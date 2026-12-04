"""Unit tests for Growing Degree Days (GDD) calculator."""

import unittest

from weather.gdd import calculate_daily_gdd


class TestWeatherGDD(unittest.TestCase):
    def test_daily_gdd_calculation(self) -> None:
        self.assertEqual(calculate_daily_gdd(20.0, 30.0, t_base_c=10.0), 15.0)
        self.assertEqual(calculate_daily_gdd(4.0, 8.0, t_base_c=10.0), 0.0)


if __name__ == "__main__":
    unittest.main()
