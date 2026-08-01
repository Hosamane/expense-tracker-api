from pydantic import BaseModel,Field,ConfigDict
from decimal import Decimal
from datetime import date
from uuid import UUID,uuid4
class ExpenseCreate(BaseModel):
    title: str = Field(min_length=1)
    amount: Decimal = Field(gt=0)
    category: str = Field(min_length=1)
    date: date

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "title": "Lunch",
                "amount": 250,
                "category": "Food",
                "date": "2026-08-02",
            }
        }
    )

class Expense(BaseModel):
    id:UUID
    title:str
    amount:Decimal
    category:str
    date:date

def create_expense(data: ExpenseCreate)->Expense:
    return Expense(
        id=uuid4(),
        title=data.title,
        amount=data.amount,
        category=data.category,
        date=data.date,
    )


class TotalResponse(BaseModel):
    category: str | None = None
    total: Decimal

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "category": "Food",
                "total": "350.50"
            }
        }
    )


class CategoryTotalResponse(BaseModel):
    category: str
    total: Decimal

class DeleteResponse(BaseModel):
    message: str

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "message": "Expense deleted successfully"
            }
        }
    )