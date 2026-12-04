"""Unit tests for API pagination helper."""

import unittest

from platform_ops.pagination import paginate


class TestPagination(unittest.TestCase):
    def test_paginate_slices_and_metadata(self) -> None:
        res = paginate([1, 2, 3, 4, 5], page=2, page_size=2)
        self.assertEqual(res["items"], [3, 4])
        self.assertEqual(res["total"], 5)
        self.assertTrue(res["has_next"])


if __name__ == "__main__":
    unittest.main()
