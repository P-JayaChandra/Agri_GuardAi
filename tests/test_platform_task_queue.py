"""Unit tests for background task queue."""

import unittest

from platform_ops.task_queue import BackgroundTaskQueue


class TestBackgroundTaskQueue(unittest.TestCase):
    def test_enqueue_and_process(self) -> None:
        q = BackgroundTaskQueue()
        q.enqueue("sum_job", lambda a, b: a + b, 3, 4)
        self.assertEqual(q.pending_count(), 1)
        out = q.process_next()
        self.assertEqual(out["status"], "completed")
        self.assertEqual(out["result"], 7)
        self.assertEqual(q.pending_count(), 0)


if __name__ == "__main__":
    unittest.main()
