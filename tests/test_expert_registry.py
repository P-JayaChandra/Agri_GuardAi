"""Unit tests for expert verification registry."""

import unittest

from expert.registry import ExpertRegistry


class TestExpertRegistry(unittest.TestCase):
    def test_register_and_verify(self) -> None:
        reg = ExpertRegistry()
        reg.register("exp-1", "Dr. Rao", "plant_pathology")
        self.assertEqual(len(reg.list_verified()), 0)
        reg.verify("exp-1")
        self.assertEqual(len(reg.list_verified()), 1)


if __name__ == "__main__":
    unittest.main()
