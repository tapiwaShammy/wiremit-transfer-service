
def test_create_valid_transfer(client):
    data = client["client"].post(
        "/transfers",
        json={
            "customer_id": client["customer_id"],
            "recipient_id": client["recipient_id"],
            "amount": "100.00",
        },
    )

    assert data.status_code == 201
    result = data.json()

    assert result["amount"] == "100.00"
    assert result["fee"] == "3.00"
    assert result["total"] == "103.00"
    assert result["status"] == "PENDING"


def test_reject_transfer_below_minimum(client):
    response = client["client"].post(
        "/transfers",
        json={
            "customer_id": client["customer_id"],
            "recipient_id": client["recipient_id"],
            "amount": "5.00",
        },
    )

    assert response.status_code == 422


def test_reject_recipient_owned_by_another_customer(client):
    response = client["client"].post(
        "/transfers",
        json={
            "customer_id": client["other_customer_id"],
            "recipient_id": client["recipient_id"],
            "amount": "100.00",
        },
    )

    assert response.status_code == 404


def test_get_transfer(client):
    created = client["client"].post(
        "/transfers",
        json={
            "customer_id": client["customer_id"],
            "recipient_id": client["recipient_id"],
            "amount": "50.00",
        },
    )

    transfer_id = created.json()["transfer_id"]

    response = client["client"].get(f"/transfers/{transfer_id}")

    assert response.status_code == 200
    assert response.json()["transfer_id"] == transfer_id


def test_cancel_pending_transfer(client):
    created = client["client"].post(
        "/transfers",
        json={
            "customer_id": client["customer_id"],
            "recipient_id": client["recipient_id"],
            "amount": "100.00",
        },
    )

    transfer_id = created.json()["transfer_id"]

    response = client["client"].patch(
        f"/transfers/{transfer_id}/cancel"
    )

    assert response.status_code == 200
    assert response.json()["status"] == "CANCELLED"


def test_get_customer_transfer_history(client):
    client["client"].post(
        "/transfers",
        json={
            "customer_id": client["customer_id"],
            "recipient_id": client["recipient_id"],
            "amount": "50.00",
        },
    )

    response = client["client"].get(
        f"/customers/{client['customer_id']}/transfers"
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
