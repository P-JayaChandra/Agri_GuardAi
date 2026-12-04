"""Unit tests for core logging configuration and domain exceptions."""

import json
import logging
import unittest

from core.exceptions import (
    AgriGuardError,
    DatabaseError,
    NotFoundError,
    ServiceUnavailableError,
    ValidationError,
)
from core.logging_config import JsonFormatter, configure_logging


class TestDomainExceptions(unittest.TestCase):
    def test_base_exception_to_dict(self) -> None:
        err = AgriGuardError("Something failed", details={"field": "crop"})
        self.assertEqual(err.status_code, 500)
        self.assertEqual(err.error_code, "INTERNAL_ERROR")
        self.assertEqual(
            err.to_dict(),
            {
                "error": "INTERNAL_ERROR",
                "message": "Something failed",
                "details": {"field": "crop"},
            },
        )

    def test_specialized_exceptions_status_codes(self) -> None:
        self.assertEqual(ValidationError("bad input").status_code, 400)
        self.assertEqual(NotFoundError("missing").status_code, 404)
        self.assertEqual(ServiceUnavailableError("down").status_code, 503)
        self.assertEqual(DatabaseError("db fail").status_code, 500)


class TestLoggingConfig(unittest.TestCase):
    def test_json_formatter_outputs_valid_json(self) -> None:
        formatter = JsonFormatter()
        record = logging.LogRecord(
            name="agriguard.test",
            level=logging.INFO,
            pathname=__file__,
            lineno=10,
            msg="Test log %s",
            args=("event",),
            exc_info=None,
        )
        record.request_id = "req-123"
        output = formatter.format(record)
        parsed = json.loads(output)
        self.assertEqual(parsed["level"], "INFO")
        self.assertEqual(parsed["logger"], "agriguard.test")
        self.assertEqual(parsed["message"], "Test log event")
        self.assertEqual(parsed["request_id"], "req-123")

    def test_configure_logging_returns_logger_with_level(self) -> None:
        logger = configure_logging(level="DEBUG", json_format=True, logger_name="agriguard.unit")
        self.assertEqual(logger.level, logging.DEBUG)
        self.assertTrue(len(logger.handlers) >= 1)


if __name__ == "__main__":
    unittest.main()
