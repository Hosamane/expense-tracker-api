from pydantic import BaseModel,Field
from decimal import Decimal
from datetime import date
from uuid import UUID,uuid4
class ExpenseCreate(BaseModel):
    title:str =Field(min_length=1)
    amount: Decimal = Field(gt=0)
    category: str=Field(min_length=1)
    date: date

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