"""Unit tests for circuit breaker."""

import unittest

from platform_ops.circuit_breaker import CircuitBreaker, CircuitBreakerOpenError


class FakeClock:
    def __init__(self) -> None:
        self.now = 100.0

    def __call__(self) -> float:
        return self.now

    def advance(self, sec: float) -> None:
        self.now += sec


class TestCircuitBreaker(unittest.TestCase):
    def test_opens_after_threshold_and_recovers(self) -> None:
        clock = FakeClock()
        cb = CircuitBreaker(failure_threshold=2, recovery_seconds=10.0, clock=clock)

        def fail() -> None:
            raise ValueError("boom")

        for _ in range(2):
            with self.assertRaises(ValueError):
                cb.call(fail)

        self.assertEqual(cb.state, "open")
        with self.assertRaises(CircuitBreakerOpenError):
            cb.call(lambda: "ok")

        clock.advance(10.5)
        self.assertEqual(cb.call(lambda: "ok"), "ok")
        self.assertEqual(cb.state, "closed")


if __name__ == "__main__":
    unittest.main()
