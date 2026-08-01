def test_create_expense(client):
    response = client.post(
        "/expenses",
        json={
            "title": "Lunch",
            "amount": 250,
            "category": "Food",
            "date": "2026-08-02",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == "Lunch"
    assert data["amount"] == "250"
    assert data["category"] == "Food"


def test_invalid_amount(client):

    response = client.post(
        "/expenses",
        json={
            "title": "Lunch",
            "amount": -100,
            "category": "Food",
            "date": "2026-08-02",
        },
    )

    assert response.status_code == 422