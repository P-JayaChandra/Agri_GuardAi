"""Unit tests for expert advisory templates."""

import unittest

from expert.templates import render_advisory_template


class TestAdvisoryTemplates(unittest.TestCase):
    def test_render_advisory_template(self) -> None:
        msg = render_advisory_template("fungal_blight", "tomato")
        self.assertTrue(msg.startswith("[TOMATO]"))
        self.assertIn("copper fungicide", msg)


if __name__ == "__main__":
    unittest.main()
