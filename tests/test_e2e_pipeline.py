"""End-to-end integration test across AI, risk, irrigation, and market modules."""

import unittest

from ai.disease_classifier import classify_leaf_disease
from ai.explainability import compute_feature_attributions
from ai.preprocessing import compute_channel_stats, normalize_rgb_pixels
from ai.segmentation import segment_leaf_pixels
from irrigation.scheduler import recommend_irrigation_schedule
from market.mandi_compare import rank_mandis_by_net_profit


class TestEndToEndPipeline(unittest.TestCase):
    def test_full_agricultural_intelligence_flow(self) -> None:
        norm = normalize_rgb_pixels([(20, 200, 20), (180, 40, 20)])
        stats = compute_channel_stats(norm)
        self.assertGreater(stats["mean_g"], 0.4)

        seg = segment_leaf_pixels(norm)
        lesion_ratio = 1.0 - seg["vegetation_ratio"]
        diagnosis = classify_leaf_disease(lesion_ratio=lesion_ratio, yellowing_index=0.1, humidity_pct=82.0)
        self.assertEqual(diagnosis["disease"], "late_blight")

        drivers = compute_feature_attributions({"lesion_ratio": lesion_ratio, "humidity": 0.82})
        self.assertEqual(len(drivers), 2)

        sched = recommend_irrigation_schedule(soil_moisture_pct=18.0)
        self.assertTrue(sched["irrigate_now"])

        mandis = rank_mandis_by_net_profit(
            10.0,
            [{"mandi": "Guntur", "price_per_quintal": 2400.0, "distance_km": 15.0}],
        )
        self.assertEqual(mandis[0]["mandi"], "Guntur")


if __name__ == "__main__":
    unittest.main()
