from uuid import UUID

from .schemas import Expense
from .storage import load_expenses, save_expenses


class ExpenseRepository:

    def get_all(self) -> list[Expense]:
        """Return all expenses."""
        return load_expenses()

    def add(self, expense: Expense) -> Expense:
        """Add a new expense."""
        expenses = load_expenses()
        expenses.append(expense)
        save_expenses(expenses)
        return expense

    def find_by_id(self, expense_id: UUID) -> Expense | None:
        """Find an expense by its ID."""
        expenses = load_expenses()

        for expense in expenses:
            if expense.id == expense_id:
                return expense

        return None

    def find_by_category(self, category: str) -> list[Expense]:
        """Return all expenses for a category."""
        expenses = load_expenses()

        return [
            expense
            for expense in expenses
            if expense.category.lower() == category.lower()
        ]

    def delete(self, expense_id: str) -> bool:
        expense_id = UUID(expense_id)

        expenses = load_expenses()

        print("Deleting:", expense_id)

        for expense in expenses:
            print("----------------")
            print("Stored ID :", expense.id)
            print("Input ID  :", expense_id)
            print("Equal?    :", expense.id == expense_id)

        filtered = [
            expense
            for expense in expenses
            if expense.id != expense_id
        ]

        print("Before:", len(expenses))
        print("After :", len(filtered))

        if len(filtered) == len(expenses):
            return False

        save_expenses(filtered)
        return True