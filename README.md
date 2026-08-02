# Expense Tracker API

## What I Built

A REST API built with **FastAPI** for managing personal expenses. The API allows users to:

* Add a new expense
* View all expenses
* Filter expenses by category
* Calculate total expenses
* Calculate total expenses by category
* Delete an expense

Expenses are stored in a local JSON file (`src/data/expenses.json`), so no external database is required.

**Tech Stack**

* Python 3.13
* FastAPI
* Pydantic
* Uvicorn
* Pytest

---

## Installation

### Prerequisites
Python 3.13 or later

If uv is not installed, install it using:
```bash
pip install uv
```
### Verify the installation:
```bash
uv --version
```
### Clone the Repository
```bash
git clone https://github.com/Hosamane/expense-tracker-api.git
```

Move into the project directory:
```bash
cd expense-tracker-api
```


### Activate the Virtual Environment

**Windows (PowerShell)**

```powershell
.venv\Scripts\Activate
```

**Linux/macOS**

```bash
source .venv/bin/activate
```

## Install Dependencies

```bash
uv sync
```


---

## Run the Server

Start the development server:

```bash
uv run uvicorn src.main:app --reload
```

The API will be available at:

* API: `http://127.0.0.1:8000`
* Swagger UI: `http://127.0.0.1:8000/docs`
* OpenAPI Schema: `http://127.0.0.1:8000/openapi.json`

---

## Run Tests

Execute the automated test suite:

```bash
uv run pytest
```
### Expected output:
  
### 6 passed



## Project Structure

```text
expense-tracker/
├── README.md
├── AI_NOTES.md
├── pyproject.toml
├── uv.lock
├── src/
│   ├── main.py
│   ├── repository.py
│   ├── routes.py
│   ├── schemas.py
│   ├── services.py
│   ├── storage.py
│   └── data/
│       └── expenses.json
└── tests/
    ├── conftest.py
    ├── test_create.py
    ├── test_delete.py
    ├── test_get.py
    └── test_total.py
```
