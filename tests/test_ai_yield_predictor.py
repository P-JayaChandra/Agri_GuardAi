"""Unit tests for crop yield predictor."""

import unittest

from ai.yield_predictor import predict_expected_yield


class TestYieldPredictor(unittest.TestCase):
    def test_predict_expected_yield(self) -> None:
        res = predict_expected_yield(25.0, health_index=90.0, fertility_score=80.0, area_hectares=2.0)
        self.assertEqual(res["expected_quintals_per_ha"], 21.5)
        self.assertEqual(res["total_expected_quintals"], 43.0)


if __name__ == "__main__":
    unittest.main()
