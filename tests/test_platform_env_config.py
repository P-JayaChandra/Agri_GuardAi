"""Unit tests for typed environment configuration loader."""

import unittest

from platform_ops.env_config import load_app_settings


class TestEnvConfig(unittest.TestCase):
    def test_loads_defaults_and_overrides(self) -> None:
        settings = load_app_settings(
            {"AGRIGUARD_DEBUG": "true", "AGRIGUARD_PORT": "8080", "AGRIGUARD_LOG_LEVEL": "debug"}
        )
        self.assertTrue(settings["debug"])
        self.assertEqual(settings["port"], 8080)
        self.assertEqual(settings["log_level"], "DEBUG")


if __name__ == "__main__":
    unittest.main()
