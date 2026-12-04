"""Unit tests for soil pH remediation."""

import unittest

from soil.remediation import recommend_ph_remediation


class TestSoilRemediation(unittest.TestCase):
    def test_acidic_alkaline_and_optimal(self) -> None:
        self.assertEqual(recommend_ph_remediation(4.8)["amendment"], "agricultural_lime")
        self.assertEqual(recommend_ph_remediation(8.3)["amendment"], "gypsum_or_sulfur")
        self.assertEqual(recommend_ph_remediation(6.5)["status"], "optimal")


if __name__ == "__main__":
    unittest.main()
