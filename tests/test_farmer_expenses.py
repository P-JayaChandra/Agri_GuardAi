"""Unit tests for farmer expense tracker."""

import unittest

from farmer.expenses import ExpenseTracker


class TestExpenseTracker(unittest.TestCase):
    def test_expenses_and_net_profit(self) -> None:
        tracker = ExpenseTracker()
        tracker.add_expense("f1", "seeds", 1500.0)
        tracker.add_expense("f1", "fertilizer", 2500.0)
        self.assertEqual(tracker.total_expenses("f1"), 4000.0)
        self.assertEqual(tracker.net_profit("f1", gross_revenue=12000.0), 8000.0)


if __name__ == "__main__":
    unittest.main()
