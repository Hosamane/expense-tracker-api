def test_delete_expense(client):

    response = client.post(
        "/expenses",
        json={
            "title": "Lunch",
            "amount": 200,
            "category": "Food",
            "date": "2026-08-02",
        },
    )

    expense_id = response.json()["id"]

    delete_response = client.delete(f"/expenses/{expense_id}")

    assert delete_response.status_code == 200

    response = client.get("/expenses")

    assert response.json() == []