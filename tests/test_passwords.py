"""Unit tests for PBKDF2 password hashing."""

import unittest

from core.passwords import hash_password, verify_password


class TestPasswords(unittest.TestCase):
    def test_hash_and_verify(self) -> None:
        hashed = hash_password("s3cure-agri-pass", iterations=10_000)
        self.assertTrue(verify_password("s3cure-agri-pass", hashed))
        self.assertFalse(verify_password("wrong-pass", hashed))


if __name__ == "__main__":
    unittest.main()
