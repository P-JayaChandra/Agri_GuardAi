"""Unit tests for rate limiting and input sanitization utilities."""

import unittest

from core.exceptions import ValidationError
from core.rate_limiter import RateLimiter
from core.sanitizer import sanitize_crop_name, sanitize_text, validate_coordinates


class FakeClock:
    def __init__(self, start: float = 100.0) -> None:
        self.now = start

    def __call__(self) -> float:
        return self.now

    def advance(self, seconds: float) -> None:
        self.now += seconds


class TestRateLimiter(unittest.TestCase):
    def test_sliding_window_allows_and_blocks(self) -> None:
        clock = FakeClock()
        limiter = RateLimiter(max_requests=2, window_seconds=10.0, clock=clock)

        self.assertEqual(limiter.allow("farmer-1"), (True, 1))
        self.assertEqual(limiter.allow("farmer-1"), (True, 0))
        self.assertEqual(limiter.allow("farmer-1"), (False, 0))

        clock.advance(10.1)
        self.assertEqual(limiter.allow("farmer-1"), (True, 1))


class TestSanitizer(unittest.TestCase):
    def test_sanitize_text_strips_control_chars_and_truncates(self) -> None:
        self.assertEqual(sanitize_text("  hello\x00world\n ", max_length=10), "helloworld")

    def test_sanitize_crop_name_valid_and_invalid(self) -> None:
        self.assertEqual(sanitize_crop_name("Paddy-Rice_1"), "Paddy-Rice_1")
        with self.assertRaises(ValidationError):
            sanitize_crop_name("Rice; DROP TABLE crops;")

    def test_validate_coordinates_bounds(self) -> None:
        self.assertEqual(validate_coordinates(17.385, 78.4867), (17.385, 78.4867))
        with self.assertRaises(ValidationError):
            validate_coordinates(95.0, 78.0)
        with self.assertRaises(ValidationError):
            validate_coordinates(17.0, 200.0)


if __name__ == "__main__":
    unittest.main()
