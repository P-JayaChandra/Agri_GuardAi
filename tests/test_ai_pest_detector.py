"""Unit tests for AI pest detector."""

import unittest

from ai.pest_detector import detect_pest_infestation


class TestPestDetector(unittest.TestCase):
    def test_high_infestation(self) -> None:
        res = detect_pest_infestation(chewed_edge_ratio=0.7, spot_cluster_count=15, temp_c=29.0)
        self.assertEqual(res["level"], "high")
        self.assertEqual(res["suspected_pest_group"], "chewing_caterpillar_or_borer")

    def test_low_infestation(self) -> None:
        res = detect_pest_infestation(chewed_edge_ratio=0.05, spot_cluster_count=1, temp_c=18.0)
        self.assertEqual(res["level"], "low")


if __name__ == "__main__":
    unittest.main()
