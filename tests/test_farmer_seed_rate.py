"""Unit tests for seed rate calculator."""

import unittest

from farmer.seed_rate import calculate_seed_required_kg


class TestSeedRate(unittest.TestCase):
    def test_seed_rate_with_germination_adjustment(self) -> None:
        self.assertEqual(calculate_seed_required_kg(20.0, 2.0, germination_pct=80.0), 50.0)


if __name__ == "__main__":
    unittest.main()
