"""Unit tests for build/version metadata helper."""

import unittest

from platform_ops.version import get_version_info


class TestVersionInfo(unittest.TestCase):
    def test_get_version_info(self) -> None:
        info = get_version_info()
        self.assertEqual(info["app"], "AgriGuard AI")
        self.assertEqual(info["version"], "2.0.0")


if __name__ == "__main__":
    unittest.main()
