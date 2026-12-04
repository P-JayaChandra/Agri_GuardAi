"""Unit tests for FAQ search."""

import unittest

from assistant.faq_search import search_faqs


class TestFAQSearch(unittest.TestCase):
    def test_search_faqs_matches_keywords(self) -> None:
        results = search_faqs("How to control late blight?")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["topic"], "blight")


if __name__ == "__main__":
    unittest.main()
