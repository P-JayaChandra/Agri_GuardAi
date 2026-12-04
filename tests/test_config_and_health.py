"""Unit tests for configuration validation and health-check utilities."""

import os
import tempfile
import unittest

from core.config_validator import validate_port, validate_required_keys
from core.exceptions import ValidationError
from core.health import build_health_report, check_sqlite_health


class TestConfigValidator(unittest.TestCase):
    def test_validate_required_keys_passes_when_present(self) -> None:
        validate_required_keys({"SECRET_KEY": "abc", "DB_PATH": "app.db"}, ["SECRET_KEY", "DB_PATH"])

    def test_validate_required_keys_raises_on_missing(self) -> None:
        with self.assertRaises(ValidationError) as ctx:
            validate_required_keys({"SECRET_KEY": ""}, ["SECRET_KEY", "DB_PATH"])
        self.assertEqual(ctx.exception.details["missing_keys"], ["SECRET_KEY", "DB_PATH"])

    def test_validate_port_accepts_valid_and_rejects_invalid(self) -> None:
        self.assertEqual(validate_port(5000), 5000)
        with self.assertRaises(ValidationError):
            validate_port(0)
        with self.assertRaises(ValidationError):
            validate_port(70000)
        with self.assertRaises(ValidationError):
            validate_port(True)


class TestHealthCheck(unittest.TestCase):
    def test_sqlite_health_and_report(self) -> None:
        with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as tmp:
            db_path = tmp.name
        try:
            db_status = check_sqlite_health(db_path)
            self.assertEqual(db_status["status"], "healthy")

            report = build_health_report(
                db_path=db_path,
                extra_checks={"ai_service": lambda: {"status": "healthy"}},
            )
            self.assertEqual(report["status"], "healthy")
            self.assertIn("database", report["components"])
            self.assertIn("ai_service", report["components"])
        finally:
            if os.path.exists(db_path):
                os.remove(db_path)

    def test_report_degraded_when_component_unhealthy(self) -> None:
        report = build_health_report(
            extra_checks={"weather_api": lambda: {"status": "unhealthy", "error": "timeout"}}
        )
        self.assertEqual(report["status"], "degraded")


if __name__ == "__main__":
    unittest.main()
