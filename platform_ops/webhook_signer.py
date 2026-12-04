"""HMAC-SHA256 webhook payload signing and verification."""

import hashlib
import hmac


def sign_webhook_payload(payload: bytes, secret: str) -> str:
    """Compute hex HMAC-SHA256 signature for an outgoing webhook payload."""
    return hmac.new(secret.encode("utf-8"), payload, hashlib.sha256).hexdigest()


def verify_webhook_signature(payload: bytes, signature: str, secret: str) -> bool:
    """Verify an incoming webhook HMAC-SHA256 signature."""
    expected = sign_webhook_payload(payload, secret)
    return hmac.compare_digest(signature, expected)
