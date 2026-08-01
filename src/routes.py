from uuid import UUID

from fastapi import APIRouter, HTTPException, Query

from .schemas import Expense, ExpenseCreate
from .services import ExpenseService

router = APIRouter(prefix="/expenses", tags=["Expenses"])

service = ExpenseService()


@router.post(
    "",
    response_model=Expense,
    status_code=201
)
def create_expense(expense: ExpenseCreate):
    return service.create_expense(expense)



@router.get(
    "",
    response_model=list[Expense]
)
def get_expenses(
    category: str | None = Query(default=None)
):
    if category:
        return service.get_expenses_by_category(category)

    return service.get_all_expenses()


@router.get("/total")
def get_total(
    category: str | None = Query(default=None)
):
    if category:
        return {
            "category": category,
            "total": service.get_total_by_category(category)
        }

    return {
        "total": service.get_total_expenses()
    }


@router.delete("/{expense_id}")
def delete_expense(expense_id: UUID):

    deleted = service.delete_expense(expense_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return {
        "message": "Expense deleted successfully"
    }