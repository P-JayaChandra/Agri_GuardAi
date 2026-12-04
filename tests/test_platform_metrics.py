"""Unit tests for platform metrics collector."""

import unittest

from platform_ops.metrics import MetricsCollector


class TestMetricsCollector(unittest.TestCase):
    def test_counters_and_latencies(self) -> None:
        metrics = MetricsCollector()
        metrics.increment("api.requests")
        metrics.increment("api.requests", 2)
        metrics.observe_latency("api.predict", 10.0)
        metrics.observe_latency("api.predict", 20.0)

        snap = metrics.snapshot()
        self.assertEqual(snap["counters"]["api.requests"], 3)
        self.assertEqual(snap["avg_latency_ms"]["api.predict"], 15.0)


if __name__ == "__main__":
    unittest.main()
