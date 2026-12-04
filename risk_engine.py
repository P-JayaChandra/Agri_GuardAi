class RiskEngine:
    """
    AgriGuard AI Risk Calculation Engine
    Computes field risk scores using crop, disease probability, climate signals, soil, and growth stage inputs.
    """
    
    @staticmethod
    def calculate_overall_risk(disease_risk=72, climate_risk=81, soil_risk=34, water_stress=45, growth_stage="Tillering"):
        # Weighted composite risk calculation
        # Disease: 35%, Climate: 35%, Soil: 15%, Water Stress: 15%
        raw_score = (disease_risk * 0.35) + (climate_risk * 0.35) + (soil_risk * 0.15) + (water_stress * 0.15)
        
        # Growth stage vulnerability multiplier (Tillering and Flowering are high risk)
        stage_multipliers = {
            "Seedling": 1.05,
            "Tillering": 1.10,
            "Panicle Initiation": 1.12,
            "Flowering": 1.15,
            "Grain Filling": 1.05,
            "Maturity": 0.95
        }
        multiplier = stage_multipliers.get(growth_stage, 1.0)
        overall_score = min(100, int(round(raw_score * multiplier)))

        # Risk Classification
        if overall_score <= 30:
            level = "LOW"
            badge_color = "success"
            indicator_emoji = "🟢"
        elif overall_score <= 60:
            level = "MODERATE"
            badge_color = "warning"
            indicator_emoji = "🟡"
        elif overall_score <= 80:
            level = "HIGH"
            badge_color = "orange"
            indicator_emoji = "🟠"
        else:
            level = "CRITICAL"
            badge_color = "danger"
            indicator_emoji = "🔴"

        return {
            "overall_score": overall_score,
            "disease_risk": disease_risk,
            "climate_risk": climate_risk,
            "soil_risk": soil_risk,
            "water_stress": water_stress,
            "risk_level": level,
            "badge_color": badge_color,
            "indicator_emoji": indicator_emoji,
            "explainable_drivers": RiskEngine._generate_explainability(level, disease_risk, climate_risk, soil_risk, growth_stage)
        }

    @staticmethod
    def _generate_explainability(risk_level, disease_risk, climate_risk, soil_risk, growth_stage):
        detected = []
        why_matters = []
        action = []

        if climate_risk >= 70:
            detected.append("Recent heavy rainfall & high atmospheric humidity (78%) detected")
            why_matters.append("High humidity during warm temperatures accelerates bacterial and fungal growth")

        if disease_risk >= 60:
            detected.append("Fungal leaf spot symptoms / leaf blast signatures identified on crop leaves")
            why_matters.append("Fungal spores spread quickly across dense canopy during early growth stages")

        if soil_risk >= 30:
            detected.append("Soil moisture levels remain elevated in Clay Loam terrain")
            why_matters.append("Poor soil drainage retains standing water, increasing root rot susceptibility")

        if growth_stage:
            detected.append(f"Crop is currently in the active '{growth_stage}' growth phase")
            why_matters.append("Active growth stages require maximum plant vigor; infections can drop final yield by up to 30%")

        action.append("Inspect lower stems and leaves daily for brown spots or water-soaked lesions")
        action.append("Avoid unnecessary overhead irrigation; clear field drainage outlets immediately")
        action.append("Avoid applying excessive nitrogen fertilizer during high-humidity spells")
        action.append("If symptoms worsen or spread past 10% of field, request immediate Expert Review")

        return {
            "what_we_detected": detected,
            "why_this_matters": why_matters,
            "what_you_should_do": action,
            "confidence": 87
        }

    @staticmethod
    def compare_historical_risk(current_score, previous_scores):
        """Compare current risk score against historical scores for trend analysis."""
        if not previous_scores:
            return {"delta": 0, "historical_avg": float(current_score), "trend": "stable"}
        avg = round(sum(previous_scores) / len(previous_scores), 2)
        delta = round(current_score - previous_scores[-1], 2)
        trend = "worsening" if delta > 2 else ("improving" if delta < -2 else "stable")
        return {"delta": delta, "historical_avg": avg, "trend": trend}

    @staticmethod
    def predict_short_term_risk(current_score, forecast_rain_mm=0.0, forecast_temp_c=30.0):
        """Project 48-hour risk score based on forecasted rainfall and temperature."""
        adjustment = 0.0
        if forecast_rain_mm >= 50.0:
            adjustment += 8.0
        if forecast_temp_c >= 38.0:
            adjustment += 7.0
        elif forecast_temp_c <= 10.0:
            adjustment += 5.0
        projected = min(100, max(0, int(round(current_score + adjustment))))
        return {"projected_score_48h": projected, "delta": projected - current_score}
