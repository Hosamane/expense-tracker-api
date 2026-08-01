from uuid import UUID
from typing import Union
from fastapi import APIRouter, HTTPException, Query

from .schemas import Expense, ExpenseCreate,TotalResponse,DeleteResponse,CategoryTotalResponse
from .services import ExpenseService

router = APIRouter(prefix="/expenses", tags=["Expenses"])

service = ExpenseService()


@router.post(
    "",
    response_model=Expense,
    status_code=201,
    summary="Create a new expense",
    description="Adds a new expense to the expense tracker.",
)
def create_expense(expense: ExpenseCreate):
    return service.create_expense(expense)



@router.get(
    "",
    response_model=list[Expense],
    summary="List expenses",
    description="Returns all expenses or filters them by category.",
)
def get_expenses(
    category: str | None = Query(default=None)
):
    if category:
        return service.get_expenses_by_category(category)

    return service.get_all_expenses()

@router.get(
    "/total",
    response_model=TotalResponse,
    summary="Calculate total expenses",
    description="Returns the total expense amount. Optionally filters by category.",
)
def get_total(category: str | None = Query(default=None)):
    if category:
        return TotalResponse(
            category=category,
            total=service.get_total_by_category(category),
        )

    return TotalResponse(
        category=None,
        total=service.get_total_expenses(),
    )

@router.delete(
    "/{expense_id}",response_model=DeleteResponse,
    summary="Delete an expense",
    description="Deletes an expense by its UUID.",
)
def delete_expense(expense_id: UUID):

    deleted = service.delete_expense(expense_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return DeleteResponse(
        message="Expense deleted successfully"
    )