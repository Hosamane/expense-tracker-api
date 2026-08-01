from pathlib import Path
import json
from typing import List

from .schemas import Expense
DATA_FILE = Path(__file__).parent / "data" / "expenses.json"

def load_expenses() -> List[Expense]:
    """
    Read all teh expensesfrom the json file.
    Returns all the list of Expenses objects.
    """

    if not DATA_FILE.exists():
        return []

    with open(DATA_FILE,"r",encoding="utf-8") as file:
        data=json.load(file)

    return [Expense.model_validate(item) for item in data]

def save_expenses(expenses:List[Expense])->None:
    """
    save all the expenses to the json file
    """

    with open(DATA_FILE,"w",encoding="utf-8") as file:
        json.dump(
            [expense.model_dump(mode="json") for expense in expenses],
            file,
            indent=4,
        )