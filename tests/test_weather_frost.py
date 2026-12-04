"""Unit tests for frost risk advisory."""

import unittest

from weather.frost import evaluate_frost_risk


class TestFrostRisk(unittest.TestCase):
    def test_frost_risk_levels(self) -> None:
        self.assertTrue(evaluate_frost_risk(1.0, 0.0)["protect_seedlings"])
        self.assertFalse(evaluate_frost_risk(14.0, 10.0)["protect_seedlings"])


if __name__ == "__main__":
    unittest.main()
