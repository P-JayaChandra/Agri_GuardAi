"""Unit tests for voice transcript normalizer."""

import unittest

from assistant.voice_normalizer import normalize_voice_transcript


class TestVoiceNormalizer(unittest.TestCase):
    def test_normalizes_whitespace(self) -> None:
        self.assertEqual(normalize_voice_transcript("  check   paddy \n leaf  "), "check paddy leaf")


if __name__ == "__main__":
    unittest.main()
