"""Stateless HMAC-SHA256 CSRF token generation and verification."""

import hashlib
import hmac
import secrets


def generate_csrf_token(session_id: str, secret_key: str) -> str:
    """Generate a session-bound CSRF token."""
    nonce = secrets.token_hex(16)
    msg = f"{session_id}:{nonce}".encode("utf-8")
    sig = hmac.new(secret_key.encode("utf-8"), msg, hashlib.sha256).hexdigest()
    return f"{nonce}.{sig}"


def verify_csrf_token(token: str, session_id: str, secret_key: str) -> bool:
    """Verify a session-bound CSRF token."""
    if "." not in token:
        return False
    nonce, sig = token.split(".", 1)
    msg = f"{session_id}:{nonce}".encode("utf-8")
    expected = hmac.new(secret_key.encode("utf-8"), msg, hashlib.sha256).hexdigest()
    return hmac.compare_digest(sig, expected)
