def test_total_expenses(client):

    client.post(
        "/expenses",
        json={
            "title": "Lunch",
            "amount": 200,
            "category": "Food",
            "date": "2026-08-02",
        },
    )

    client.post(
        "/expenses",
        json={
            "title": "Coffee",
            "amount": 100,
            "category": "Food",
            "date": "2026-08-02",
        },
    )

    response = client.get("/expenses/total")

    assert response.status_code == 200

    assert response.json()["total"] == "300"