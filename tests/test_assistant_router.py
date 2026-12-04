"""Unit tests for multilingual assistant router."""

import unittest

from assistant.router import route_farmer_query


class TestAssistantRouter(unittest.TestCase):
    def test_english_and_telugu_routing(self) -> None:
        self.assertEqual(route_farmer_query("What is the mandi price today?", "en")["intent"], "market")
        self.assertEqual(route_farmer_query("వర్షం పడుతుందా?", "te")["intent"], "weather")


if __name__ == "__main__":
    unittest.main()
