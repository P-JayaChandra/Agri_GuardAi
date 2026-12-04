"""PBKDF2-HMAC-SHA256 password hashing and constant-time verification."""

import hashlib
import hmac
import secrets


def hash_password(password: str, iterations: int = 100_000) -> str:
    """Hash a plaintext password with a random 16-byte salt."""
    if not password:
        raise ValueError("password must not be empty")
    salt = secrets.token_hex(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("ascii"), iterations)
    return f"pbkdf2_sha256${iterations}${salt}${dk.hex()}"


def verify_password(password: str, stored_hash: str) -> bool:
    """Verify a plaintext password against a stored PBKDF2 hash."""
    try:
        scheme, iter_str, salt, expected_hex = stored_hash.split("$", 3)
        if scheme != "pbkdf2_sha256":
            return False
        iterations = int(iter_str)
    except ValueError:
        return False
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("ascii"), iterations)
    return hmac.compare_digest(dk.hex(), expected_hex)
