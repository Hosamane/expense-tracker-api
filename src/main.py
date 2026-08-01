from fastapi import FastAPI

from .routes import router

from fastapi import FastAPI
tags_metadata = [
    {
        "name": "Expenses",
        "description": "Operations for managing personal expenses."
    }
]
app = FastAPI(
    title="Smart Expense Tracker API",
    description="""
A REST API for managing personal expenses.

## Features

- Add a new expense
- View all expenses
- Filter expenses by category
- Calculate total expenses
- Delete an expense

Data is persisted in a local JSON file.
""",
    version="1.0.0",
     openapi_tags=tags_metadata,
    contact={
        "name": "Hosamane Veerabhadrappa Setty",
        "email": "hosamanevs.is22@rvce.edu.in",
    },
)

app.include_router(router)