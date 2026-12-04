"""Full-platform regression test covering security, ops, and domain modules."""

import unittest

from core.auth import Role, create_token, verify_token
from core.passwords import hash_password, verify_password
from platform_ops.csv_export import dicts_to_csv
from platform_ops.idempotency import IdempotencyStore
from platform_ops.pagination import paginate
from risk.composite import compute_composite_risk
from risk.insurance import estimate_insurance_premium


class TestPlatformRegression(unittest.TestCase):
    def test_auth_risk_insurance_and_ops_flow(self) -> None:
        pw_hash = hash_password("farmer-pass", iterations=5_000)
        self.assertTrue(verify_password("farmer-pass", pw_hash))

        token = create_token("farmer-100", Role.FARMER, secret_key="key-100", ttl_seconds=60, now=1000)
        payload = verify_token(token, secret_key="key-100", now=1010)
        self.assertEqual(payload["sub"], "farmer-100")

        comp = compute_composite_risk(70.0, 20.0, 50.0, 30.0)
        prem = estimate_insurance_premium(100_000.0, comp["composite_score"], subsidy_pct=50.0)
        self.assertGreater(prem["farmer_payable"], 0.0)

        idem = IdempotencyStore()
        idem.save("claim-100", prem)
        self.assertEqual(idem.get("claim-100"), prem)

        page = paginate([prem], page=1, page_size=10)
        csv_out = dicts_to_csv(page["items"])
        self.assertIn("farmer_payable", csv_out)


if __name__ == "__main__":
    unittest.main()
