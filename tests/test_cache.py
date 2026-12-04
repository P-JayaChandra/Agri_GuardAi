"""Unit tests for the in-memory TTL cache."""

import unittest

from core.cache import TTLCache


class FakeClock:
    def __init__(self, start: float = 1000.0) -> None:
        self.now = start

    def __call__(self) -> float:
        return self.now

    def advance(self, seconds: float) -> None:
        self.now += seconds


class TestTTLCache(unittest.TestCase):
    def test_set_get_and_expiration(self) -> None:
        clock = FakeClock()
        cache = TTLCache(default_ttl_seconds=60.0, clock=clock)

        cache.set("weather:hyd", {"temp": 31})
        self.assertEqual(cache.get("weather:hyd"), {"temp": 31})

        clock.advance(60.0)
        self.assertIsNone(cache.get("weather:hyd"))

        stats = cache.stats()
        self.assertEqual(stats["hits"], 1)
        self.assertEqual(stats["misses"], 1)
        self.assertEqual(stats["size"], 0)

    def test_delete_and_clear(self) -> None:
        cache = TTLCache(default_ttl_seconds=30.0)
        cache.set("k1", "v1")
        cache.set("k2", "v2")
        self.assertTrue(cache.delete("k1"))
        self.assertFalse(cache.delete("k1"))
        self.assertEqual(cache.get("k2"), "v2")

        cache.clear()
        self.assertEqual(cache.stats(), {"size": 0, "hits": 0, "misses": 0})


if __name__ == "__main__":
    unittest.main()
