"""Role-based access control (RBAC) and HMAC token utilities for AgriGuard AI."""

import base64
import hashlib
import hmac
import json
import time
from enum import Enum
from typing import Any, Dict, FrozenSet, Optional

from core.exceptions import AgriGuardError


class UnauthorizedError(AgriGuardError):
    """Raised when authentication fails."""

    status_code = 401
    error_code = "UNAUTHORIZED"


class ForbiddenError(AgriGuardError):
    """Raised when an authenticated actor lacks required permissions."""

    status_code = 403
    error_code = "FORBIDDEN"


class Role(str, Enum):
    FARMER = "farmer"
    EXPERT = "expert"
    ADMIN = "admin"


ROLE_PERMISSIONS: Dict[Role, FrozenSet[str]] = {
    Role.FARMER: frozenset({"scan:create", "scan:read", "field:manage", "market:read"}),
    Role.EXPERT: frozenset({"scan:read", "scan:review", "consultation:manage", "market:read"}),
    Role.ADMIN: frozenset({"*"}),
}


def has_permission(role: Role, permission: str) -> bool:
    """Return True if `role` grants `permission`."""
    perms = ROLE_PERMISSIONS.get(role, frozenset())
    return "*" in perms or permission in perms


def require_permission(role: Role, permission: str) -> None:
    """Raise ForbiddenError if `role` does not grant `permission`."""
    if not has_permission(role, permission):
        raise ForbiddenError(
            f"Role '{role.value}' lacks permission '{permission}'",
            details={"role": role.value, "permission": permission},
        )


def create_token(
    subject: str,
    role: Role,
    secret_key: str,
    ttl_seconds: int = 3600,
    now: Optional[int] = None,
) -> str:
    """Create a signed HMAC-SHA256 bearer token."""
    issued_at = int(time.time()) if now is None else now
    payload = {
        "sub": subject,
        "role": role.value,
        "iat": issued_at,
        "exp": issued_at + ttl_seconds,
    }
    encoded_payload = base64.urlsafe_b64encode(
        json.dumps(payload, separators=(",", ":"), sort_keys=True).encode("utf-8")
    ).decode("ascii")
    signature = hmac.new(
        secret_key.encode("utf-8"),
        encoded_payload.encode("ascii"),
        hashlib.sha256,
    ).hexdigest()
    return f"{encoded_payload}.{signature}"


def verify_token(
    token: str,
    secret_key: str,
    now: Optional[int] = None,
) -> Dict[str, Any]:
    """Verify an HMAC-SHA256 token and return its decoded payload."""
    if "." not in token:
        raise UnauthorizedError("Malformed token")
    encoded_payload, signature = token.split(".", 1)
    expected_sig = hmac.new(
        secret_key.encode("utf-8"),
        encoded_payload.encode("ascii"),
        hashlib.sha256,
    ).hexdigest()
    if not hmac.compare_digest(signature, expected_sig):
        raise UnauthorizedError("Invalid token signature")

    try:
        payload = json.loads(base64.urlsafe_b64decode(encoded_payload.encode("ascii")).decode("utf-8"))
    except Exception as exc:
        raise UnauthorizedError("Corrupted token payload") from exc

    current_time = int(time.time()) if now is None else now
    if current_time >= int(payload.get("exp", 0)):
        raise UnauthorizedError("Token expired")
    return payload
