from decimal import Decimal
from uuid import UUID

from .repository import ExpenseRepository
from .schemas import Expense, ExpenseCreate, create_expense


class ExpenseService:
    def __init__(self):
        self.repository = ExpenseRepository()

    def create_expense(self, data: ExpenseCreate) -> Expense:
        """
        Create a new expense.
        """
        expense = create_expense(data)
        return self.repository.add(expense)

    def get_all_expenses(self) -> list[Expense]:
        """
        Return all expenses.
        """
        return self.repository.get_all()

    def get_expenses_by_category(self, category: str) -> list[Expense]:
        """
        Return expenses of a category.
        """
        return self.repository.find_by_category(category)

    def delete_expense(self, expense_id: UUID | str) -> bool:
        """
        Delete an expense.
        """
        return self.repository.delete(str(expense_id))

    def get_total_expenses(self) -> Decimal:
        """
        Calculate total amount of all expenses.
        """
        expenses = self.repository.get_all()

        return sum(
            (expense.amount for expense in expenses),
            start=Decimal("0")
        )

    def get_total_by_category(self, category: str) -> Decimal:
        """
        Calculate total amount for one category.
        """
        expenses = self.repository.find_by_category(category)

        return sum(
            (expense.amount for expense in expenses),
            start=Decimal("0")
        )