from fastapi import FastAPI
from .repository import ExpenseRepository
app = FastAPI()

from .schemas import ExpenseCreate
from .storage import save_expenses, load_expenses
from .services import ExpenseService

service = ExpenseService()
expense = service.create_expense(
    ExpenseCreate(
        title="Diinner",
        amount=2500,
        category="FOod",
        date="2026-08-02",
    )
)

# print(repo.find_by_category("Food"))
# print(repo.find_by_id("4e48b880-f96b-4280-8ec8-326b6dcdf286"))
# repo.add(expense)
# repo.delete("4e48b880-f96b-4280-8ec8-326b6dcdf286") 
print(expense)

print(service.get_all_expenses())
print(service.get_total_expenses())
service.delete_expense(expense.id)