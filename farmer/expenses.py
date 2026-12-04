"""Agricultural expense and profit-margin tracking."""

from typing import Dict, List


class ExpenseTracker:
    """Track farming expenses and calculate net harvest profit."""

    def __init__(self) -> None:
        self._expenses: Dict[str, List[Dict[str, object]]] = {}

    def add_expense(self, farmer_id: str, category: str, amount: float) -> None:
        if amount < 0:
            raise ValueError("amount must be non-negative")
        self._expenses.setdefault(farmer_id, []).append({"category": category, "amount": amount})

    def total_expenses(self, farmer_id: str) -> float:
        return round(sum(item["amount"] for item in self._expenses.get(farmer_id, [])), 2)

    def net_profit(self, farmer_id: str, gross_revenue: float) -> float:
        return round(gross_revenue - self.total_expenses(farmer_id), 2)
