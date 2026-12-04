"""Unit tests for batch inference helper."""

import unittest

from ai.batch_inference import run_batch_inference


class TestBatchInference(unittest.TestCase):
    def test_batch_inference_preserves_order(self) -> None:
        out = run_batch_inference([1, 2, 3, 4, 5], lambda x: x * 2, batch_size=2)
        self.assertEqual(out, [2, 4, 6, 8, 10])


if __name__ == "__main__":
    unittest.main()
