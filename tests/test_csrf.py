"""Unit tests for stateless CSRF token helpers."""

import unittest

from core.csrf import generate_csrf_token, verify_csrf_token


class TestCSRF(unittest.TestCase):
    def test_generate_and_verify_csrf(self) -> None:
        tok = generate_csrf_token("sess-1", "secret-xyz")
        self.assertTrue(verify_csrf_token(tok, "sess-1", "secret-xyz"))
        self.assertFalse(verify_csrf_token(tok, "sess-2", "secret-xyz"))


if __name__ == "__main__":
    unittest.main()
