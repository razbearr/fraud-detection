from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def _get_token():
    client.post("/auth/register", json={"email": "statsuser@example.com", "password": "pass"})
    res = client.post("/auth/login", json={"email": "statsuser@example.com", "password": "pass"})
    return res.json()["access_token"]

def test_stats_authenticated():
    token = _get_token()
    res = client.get("/stats", headers={"Authorization": f"Bearer {token}"})
    assert res.status_code == 200
    data = res.json()
    assert "total_transactions" in data
    assert "fraud_rate_percent" in data

def test_stats_unauthenticated():
    res = client.get("/stats")
    assert res.status_code == 401