"""Domain-specific exceptions for AgriGuard AI."""

from typing import Any, Dict, Optional


class AgriGuardError(Exception):
    """Base exception for all AgriGuard AI domain and platform errors."""

    status_code: int = 500
    error_code: str = "INTERNAL_ERROR"

    def __init__(
        self,
        message: str,
        *,
        error_code: Optional[str] = None,
        status_code: Optional[int] = None,
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        if error_code is not None:
            self.error_code = error_code
        if status_code is not None:
            self.status_code = status_code
        self.details: Dict[str, Any] = details or {}

    def to_dict(self) -> Dict[str, Any]:
        """Serialize exception into a structured API error payload."""
        payload: Dict[str, Any] = {
            "error": self.error_code,
            "message": self.message,
        }
        if self.details:
            payload["details"] = self.details
        return payload


class ValidationError(AgriGuardError):
    """Raised when input data fails validation."""

    status_code = 400
    error_code = "VALIDATION_ERROR"


class NotFoundError(AgriGuardError):
    """Raised when a requested resource cannot be found."""

    status_code = 404
    error_code = "NOT_FOUND"


class ServiceUnavailableError(AgriGuardError):
    """Raised when an external or internal service dependency is unavailable."""

    status_code = 503
    error_code = "SERVICE_UNAVAILABLE"


class DatabaseError(AgriGuardError):
    """Raised when a database operation fails."""

    status_code = 500
    error_code = "DATABASE_ERROR"
