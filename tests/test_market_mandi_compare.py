"""Unit tests for mandi price comparison."""

import unittest

from market.mandi_compare import rank_mandis_by_net_profit


class TestMandiCompare(unittest.TestCase):
    def test_ranks_by_net_revenue_after_transport(self) -> None:
        quotes = [
            {"mandi": "Local", "price_per_quintal": 2200.0, "distance_km": 10.0},
            {"mandi": "Distant", "price_per_quintal": 2300.0, "distance_km": 80.0},
        ]
        ranked = rank_mandis_by_net_profit(quantity_quintals=10.0, mandi_quotes=quotes)
        self.assertEqual(ranked[0]["mandi"], "Local")
        self.assertGreater(ranked[0]["net_revenue"], ranked[1]["net_revenue"])


if __name__ == "__main__":
    unittest.main()
