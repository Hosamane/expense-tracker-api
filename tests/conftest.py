import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

# Add project root to Python path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.main import app

DATA_FILE = Path(__file__).resolve().parent.parent / "src" / "data" / "expenses.json"


@pytest.fixture
def client():
    DATA_FILE.write_text("[]")

    with TestClient(app) as client:
        yield client

    DATA_FILE.write_text("[]")