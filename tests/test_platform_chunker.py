"""Unit tests for iterable chunker."""

import unittest

from platform_ops.chunker import iter_chunks


class TestChunker(unittest.TestCase):
    def test_iter_chunks(self) -> None:
        self.assertEqual(list(iter_chunks([1, 2, 3, 4, 5], size=2)), [[1, 2], [3, 4], [5]])


if __name__ == "__main__":
    unittest.main()
