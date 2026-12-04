"""Unit tests for TTS response formatter."""

import unittest

from assistant.tts_formatter import format_for_tts


class TestTTSFormatter(unittest.TestCase):
    def test_expands_units_and_percent(self) -> None:
        out = format_for_tts("Apply 40 kg/ha nitrogen at 80% moisture.")
        self.assertEqual(out, "Apply 40 kilograms per hectare nitrogen at 80 percent moisture.")


if __name__ == "__main__":
    unittest.main()
