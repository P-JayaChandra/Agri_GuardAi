"""Unit tests for RBAC and HMAC token authentication."""

import unittest

from core.auth import (
    ForbiddenError,
    Role,
    UnauthorizedError,
    create_token,
    has_permission,
    require_permission,
    verify_token,
)


class TestRBAC(unittest.TestCase):
    def test_role_permissions(self) -> None:
        self.assertTrue(has_permission(Role.FARMER, "scan:create"))
        self.assertFalse(has_permission(Role.FARMER, "scan:review"))
        self.assertTrue(has_permission(Role.EXPERT, "scan:review"))
        self.assertTrue(has_permission(Role.ADMIN, "anything:goes"))

    def test_require_permission_raises_forbidden(self) -> None:
        with self.assertRaises(ForbiddenError):
            require_permission(Role.FARMER, "scan:review")


class TestTokenAuth(unittest.TestCase):
    def test_create_and_verify_token(self) -> None:
        token = create_token("farmer-1", Role.FARMER, secret_key="super-secret", ttl_seconds=60, now=1000)
        payload = verify_token(token, secret_key="super-secret", now=1030)
        self.assertEqual(payload["sub"], "farmer-1")
        self.assertEqual(payload["role"], "farmer")

    def test_expired_and_tampered_tokens_rejected(self) -> None:
        token = create_token("farmer-1", Role.FARMER, secret_key="super-secret", ttl_seconds=60, now=1000)
        with self.assertRaises(UnauthorizedError):
            verify_token(token, secret_key="super-secret", now=1060)
        with self.assertRaises(UnauthorizedError):
            verify_token(token + "tamper", secret_key="super-secret", now=1010)


if __name__ == "__main__":
    unittest.main()
