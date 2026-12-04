"""Unit tests for farmer yield records."""

import unittest

from farmer.yields import YieldRegistry


class TestYieldRegistry(unittest.TestCase):
    def test_record_harvest_calculates_yield_per_ha(self) -> None:
        reg = YieldRegistry()
        entry = reg.record_harvest("f1", "paddy", quintals=50.0, area_hectares=2.0)
        self.assertEqual(entry["yield_per_ha"], 25.0)
        self.assertEqual(len(reg.get_records("f1")), 1)


if __name__ == "__main__":
    unittest.main()
