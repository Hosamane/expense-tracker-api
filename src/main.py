from fastapi import FastAPI

from .routes import router

app = FastAPI(
    title="Smart Expense Tracker API",
    version="1.0.0",
    description="REST API for managing personal expenses"
)

app.include_router(router)