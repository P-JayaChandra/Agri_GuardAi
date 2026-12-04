"""Unit tests for crop lifecycle tracker."""

import unittest

from farmer.lifecycle import CropLifecycleTracker


class TestCropLifecycle(unittest.TestCase):
    def test_stage_transitions(self) -> None:
        tracker = CropLifecycleTracker()
        self.assertEqual(tracker.get_stage("field-1"), "unplanted")
        tracker.set_stage("field-1", "flowering")
        self.assertEqual(tracker.get_stage("field-1"), "flowering")
        with self.assertRaises(ValueError):
            tracker.set_stage("field-1", "invalid_stage")


if __name__ == "__main__":
    unittest.main()
