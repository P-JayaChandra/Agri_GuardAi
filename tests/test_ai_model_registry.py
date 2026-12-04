"""Unit tests for AI model registry."""

import unittest

from ai.model_registry import ModelRegistry


class TestModelRegistry(unittest.TestCase):
    def test_register_activate_and_rollback(self) -> None:
        registry = ModelRegistry()
        registry.register("leaf_disease", "v1.0", metrics={"f1": 0.86})
        registry.register("leaf_disease", "v1.1", metrics={"f1": 0.91}, activate=True)

        self.assertEqual(registry.get_active("leaf_disease")["version"], "v1.1")
        self.assertEqual(registry.list_versions("leaf_disease"), ["v1.0", "v1.1"])

        registry.set_active("leaf_disease", "v1.0")
        self.assertEqual(registry.get_active("leaf_disease")["version"], "v1.0")


if __name__ == "__main__":
    unittest.main()
