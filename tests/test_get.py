def test_get_all_expenses(client):

    client.post(
        "/expenses",
        json={
            "title": "Coffee",
            "amount": 120,
            "category": "Food",
            "date": "2026-08-02",
        },
    )

    response = client.get("/expenses")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["title"] == "Coffee"


def test_filter_by_category(client):

    client.post(
        "/expenses",
        json={
            "title": "Coffee",
            "amount": 120,
            "category": "Food",
            "date": "2026-08-02",
        },
    )

    client.post(
        "/expenses",
        json={
            "title": "Uber",
            "amount": 500,
            "category": "Travel",
            "date": "2026-08-02",
        },
    )

    response = client.get("/expenses?category=Food")

    data = response.json()

    assert len(data) == 1
    assert data[0]["category"] == "Food"