"""Unit tests for retry policy helper."""

import unittest

from platform_ops.retry import retry_call


class TestRetryPolicy(unittest.TestCase):
    def test_succeeds_after_transient_failures(self) -> None:
        attempts = {"count": 0}

        def flaky() -> str:
            attempts["count"] += 1
            if attempts["count"] < 3:
                raise RuntimeError("transient")
            return "ok"

        self.assertEqual(retry_call(flaky, max_attempts=3, retry_on=(RuntimeError,)), "ok")
        self.assertEqual(attempts["count"], 3)


if __name__ == "__main__":
    unittest.main()
