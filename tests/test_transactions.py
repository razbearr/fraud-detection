from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def _get_token():
    client.post("/auth/register", json={"email": "txuser@example.com", "password": "pass"})
    res = client.post("/auth/login", json={"email": "txuser@example.com", "password": "pass"})
    return res.json()["access_token"]

def test_score_transaction():
    token = _get_token()
    res = client.post(
        "/transactions/score",
        json={"amount": 9500.0, "merchant_category": "electronics", "frequency": 20},
        headers={"Authorization": f"Bearer {token}"},
    )
    assert res.status_code == 201
    data = res.json()
    assert "fraud_score" in data
    assert isinstance(data["is_fraud"], bool)

def test_score_unauthenticated():
    res = client.post(
        "/transactions/score",
        json={"amount": 100.0, "merchant_category": "grocery", "frequency": 1},
    )
    assert res.status_code == 401