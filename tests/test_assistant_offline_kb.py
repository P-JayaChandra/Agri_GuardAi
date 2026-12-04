"""Unit tests for offline assistant knowledge base."""

import unittest

from assistant.offline_kb import get_offline_response


class TestOfflineKB(unittest.TestCase):
    def test_returns_english_and_telugu_fallbacks(self) -> None:
        self.assertIn("mandi", get_offline_response("market", "en").lower())
        self.assertIn("మార్కెట్", get_offline_response("market", "te"))
        self.assertIn("offline", get_offline_response("unknown", "en").lower())


if __name__ == "__main__":
    unittest.main()
