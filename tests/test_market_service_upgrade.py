"""Unit tests for MarketService upgrades."""

import unittest

from market_service import MarketService


class TestMarketServiceUpgrade(unittest.TestCase):
    def test_rank_markets_by_net_profit(self) -> None:
        ranked = MarketService.rank_markets_by_net_profit("Rice", produce_quintals=20, transport_rate_per_km_quintal=2.5)
        self.assertGreater(len(ranked), 0)
        self.assertGreaterEqual(ranked[0]["net_profit"], ranked[-1]["net_profit"])

    def test_analyze_price_volatility_and_invalid_inputs(self) -> None:
        vol = MarketService.analyze_price_volatility([2000, 2100, 2700])
        self.assertTrue(vol["anomaly_detected"])
        with self.assertRaises(ValueError):
            MarketService.rank_markets_by_net_profit("Rice", produce_quintals=0)
        with self.assertRaises(ValueError):
            MarketService.analyze_price_volatility([])


if __name__ == "__main__":
    unittest.main()
