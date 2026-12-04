"""Unit tests for expert scan review log."""

import unittest

from expert.scan_review import ScanReviewLog


class TestScanReviewLog(unittest.TestCase):
    def test_agreement_rate(self) -> None:
        log = ScanReviewLog()
        log.record_review("s1", "exp-1", "late_blight", "late_blight")
        log.record_review("s2", "exp-1", "healthy", "early_leaf_spot")
        self.assertEqual(log.agreement_rate(), 0.5)


if __name__ == "__main__":
    unittest.main()
