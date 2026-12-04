"""Crop insurance premium and subsidy estimator based on risk score."""

from typing import Dict


def estimate_insurance_premium(
    sum_insured: float,
    composite_risk_score: float,
    subsidy_pct: float = 50.0,
) -> Dict[str, float]:
    """Compute gross premium and farmer-payable premium after government subsidy."""
    if sum_insured <= 0 or not (0.0 <= subsidy_pct <= 100.0):
        raise ValueError("Invalid sum_insured or subsidy_pct")
    rate = 0.02 + (max(0.0, min(100.0, composite_risk_score)) / 100.0) * 0.06
    gross = round(sum_insured * rate, 2)
    farmer_share = round(gross * (1.0 - subsidy_pct / 100.0), 2)
    return {"gross_premium": gross, "farmer_payable": farmer_share}
