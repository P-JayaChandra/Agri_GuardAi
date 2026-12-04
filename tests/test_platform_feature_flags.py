"""Unit tests for feature flag manager."""

import unittest

from platform_ops.feature_flags import FeatureFlagManager


class TestFeatureFlagManager(unittest.TestCase):
    def test_defaults_and_overrides(self) -> None:
        flags = FeatureFlagManager({"telugu_voice": True})
        self.assertTrue(flags.is_enabled("telugu_voice"))
        self.assertFalse(flags.is_enabled("beta_drone_sync", default=False))
        flags.set_flag("beta_drone_sync", True)
        self.assertTrue(flags.is_enabled("beta_drone_sync"))


if __name__ == "__main__":
    unittest.main()
