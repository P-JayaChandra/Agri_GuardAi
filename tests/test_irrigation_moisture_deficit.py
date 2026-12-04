"""Unit tests for soil moisture deficit calculation."""

import unittest

from irrigation.moisture_deficit import calculate_moisture_deficit_mm


class TestMoistureDeficit(unittest.TestCase):
    def test_moisture_deficit_mm(self) -> None:
        self.assertEqual(calculate_moisture_deficit_mm(40.0, 25.0, root_depth_mm=300.0), 45.0)
        self.assertEqual(calculate_moisture_deficit_mm(40.0, 42.0, root_depth_mm=300.0), 0.0)


if __name__ == "__main__":
    unittest.main()
