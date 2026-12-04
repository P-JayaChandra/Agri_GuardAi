"""Unit tests for market storage vs. sale advisory."""

import unittest

from market.storage import evaluate_storage_vs_sale


class TestMarketStorage(unittest.TestCase):
    def test_store_when_net_gain_positive(self) -> None:
        res = evaluate_storage_vs_sale(2000.0, 2300.0, 50.0, months=2)
        self.assertEqual(res["recommendation"], "store")
        self.assertEqual(res["expected_gain_per_quintal"], 200.0)


if __name__ == "__main__":
    unittest.main()
