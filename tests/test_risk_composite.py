"""Unit tests for composite risk aggregation."""

import unittest

from risk.composite import compute_composite_risk


class TestCompositeRisk(unittest.TestCase):
    def test_composite_risk_levels(self) -> None:
        high = compute_composite_risk(80.0, 60.0, 70.0, 50.0)
        self.assertEqual(high["level"], "high")
        low = compute_composite_risk(10.0, 5.0, 10.0, 0.0)
        self.assertEqual(low["level"], "low")


if __name__ == "__main__":
    unittest.main()
