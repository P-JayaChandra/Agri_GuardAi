"""Unit tests for crop insurance premium estimator."""

import unittest

from risk.insurance import estimate_insurance_premium


class TestRiskInsurance(unittest.TestCase):
    def test_premium_and_subsidy(self) -> None:
        res = estimate_insurance_premium(sum_insured=50000.0, composite_risk_score=50.0, subsidy_pct=50.0)
        self.assertEqual(res["gross_premium"], 2500.0)
        self.assertEqual(res["farmer_payable"], 1250.0)


if __name__ == "__main__":
    unittest.main()
