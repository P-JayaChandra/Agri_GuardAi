import unittest
from unittest.mock import patch

from ai_service import AIService
from data.synthetic_scenario_catalog import SCENARIOS
from market_service import MarketService
from risk_engine import RiskEngine
from weather_service import WeatherService


class TestRiskEngine(unittest.TestCase):
    """Unit tests for RiskEngine scoring, classification, and explainability."""

    def test_risk_levels_across_thresholds(self):
        cases = [
            (20, 20, 20, 20, "Maturity", "LOW", "success"),
            (50, 50, 50, 50, "Seedling", "MODERATE", "warning"),
            (70, 70, 60, 60, "Tillering", "HIGH", "orange"),
            (95, 95, 95, 95, "Flowering", "CRITICAL", "danger"),
        ]
        for disease, climate, soil, water, stage, expected_level, expected_badge in cases:
            with self.subTest(expected_level=expected_level):
                result = RiskEngine.calculate_overall_risk(
                    disease_risk=disease,
                    climate_risk=climate,
                    soil_risk=soil,
                    water_stress=water,
                    growth_stage=stage,
                )
                self.assertEqual(result["risk_level"], expected_level)
                self.assertEqual(result["badge_color"], expected_badge)
                self.assertGreaterEqual(result["overall_score"], 0)
                self.assertLessEqual(result["overall_score"], 100)

    def test_score_is_capped_at_100(self):
        result = RiskEngine.calculate_overall_risk(
            disease_risk=100,
            climate_risk=100,
            soil_risk=100,
            water_stress=100,
            growth_stage="Flowering",
        )
        self.assertEqual(result["overall_score"], 100)
        self.assertEqual(result["risk_level"], "CRITICAL")

    def test_explainability_drivers_populated(self):
        result = RiskEngine.calculate_overall_risk(
            disease_risk=75,
            climate_risk=80,
            soil_risk=40,
            water_stress=50,
            growth_stage="Tillering",
        )
        drivers = result["explainable_drivers"]
        self.assertIn("what_we_detected", drivers)
        self.assertIn("why_this_matters", drivers)
        self.assertIn("what_you_should_do", drivers)
        self.assertEqual(drivers["confidence"], 87)
        self.assertTrue(any("Tillering" in item for item in drivers["what_we_detected"]))


class TestServices(unittest.TestCase):
    """Unit tests for Weather, AI, Market services and synthetic catalog."""

    def test_weather_service_returns_location_and_metrics(self):
        weather = WeatherService.get_current_weather("Guntur")
        self.assertEqual(weather["location"], "Guntur")
        self.assertIn("temperature_celsius", weather)
        self.assertIn("humidity_percent", weather)
        self.assertIn("forecast_summary", weather)

    def test_ai_image_analysis_structure(self):
        result = AIService.analyze_crop_image("dummy.jpg", crop_name="Rice", variety="BPT-5204")
        self.assertEqual(result["crop_name"], "Rice")
        self.assertEqual(result["variety"], "BPT-5204")
        for key in (
            "issue_name",
            "disease_probability",
            "health_score",
            "ai_confidence",
            "risk_level",
            "recommended_actions",
            "disclaimer",
        ):
            self.assertIn(key, result)

    def test_voice_query_routing(self):
        cases = [
            ("yellow spots on leaf", "take_photo"),
            ("heavy rain forecast", "view_alert"),
            ("today market price", "view_markets"),
            ("general farming question", "ask_expert"),
        ]
        for query, expected_action in cases:
            with self.subTest(query=query):
                res = AIService.process_voice_query(query, lang="en")
                self.assertEqual(res["action_suggested"], expected_action)
                self.assertEqual(res["active_language"], "en")
                self.assertTrue(res["english_response"])
                self.assertTrue(res["telugu_response"])

    def test_market_livelihood_delta_calculation(self):
        sample_markets = [
            {"market_name": "Tenali", "distance_km": 45, "price_per_quintal": 2520, "trend": "+6%", "is_best": 1},
            {"market_name": "Vijayawada", "distance_km": 18, "price_per_quintal": 2450, "trend": "+4%", "is_best": 0},
        ]
        with patch.object(MarketService, "get_market_prices", return_value=sample_markets):
            delta = MarketService.calculate_livelihood_delta(
                crop_name="Rice",
                produce_quintals=50,
                base_market_name="Vijayawada",
            )
        self.assertEqual(delta["base_market"], "Vijayawada")
        self.assertEqual(delta["best_market"], "Tenali")
        self.assertEqual(delta["base_total"], 122500)
        self.assertEqual(delta["best_total"], 126000)
        self.assertEqual(delta["price_diff_per_quintal"], 70)
        self.assertEqual(delta["potential_extra_income"], 3500)

    def test_synthetic_scenario_catalog_shape(self):
        self.assertGreater(len(SCENARIOS), 0)
        self.assertEqual(len(SCENARIOS[0]), 7)


if __name__ == "__main__":
    unittest.main()
