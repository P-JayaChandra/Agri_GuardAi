"""Unit tests for market transport cost calculator."""

import unittest

from market.transport import calculate_transport_cost


class TestMarketTransport(unittest.TestCase):
    def test_calculate_transport_cost(self) -> None:
        cost = calculate_transport_cost(distance_km=20.0, weight_quintals=10.0)
        self.assertEqual(cost, 650.0)


if __name__ == "__main__":
    unittest.main()
