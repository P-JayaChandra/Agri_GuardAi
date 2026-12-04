"""Unit tests for farmer profile store."""

import unittest

from farmer.profiles import FarmerProfileStore


class TestFarmerProfiles(unittest.TestCase):
    def test_upsert_and_get_profile(self) -> None:
        store = FarmerProfileStore()
        store.upsert("f1", "Ramesh", "Guntur", language="te")
        prof = store.get("f1")
        self.assertIsNotNone(prof)
        self.assertEqual(prof["district"], "Guntur")


if __name__ == "__main__":
    unittest.main()
