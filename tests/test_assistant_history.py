"""Unit tests for assistant conversation history."""

import unittest

from assistant.history import ConversationHistory


class TestConversationHistory(unittest.TestCase):
    def test_bounded_history(self) -> None:
        hist = ConversationHistory(max_turns=2)
        hist.add_turn("f1", "q1", "r1")
        hist.add_turn("f1", "q2", "r2")
        hist.add_turn("f1", "q3", "r3")
        turns = hist.get_history("f1")
        self.assertEqual(len(turns), 2)
        self.assertEqual(turns[0]["query"], "q2")


if __name__ == "__main__":
    unittest.main()
