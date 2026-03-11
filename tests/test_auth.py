from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_register():
    res = client.post("/auth/register", json={"email": "test@example.com", "password": "secret123"})
    assert res.status_code in (201, 400)  # 400 if already exists

def test_login_invalid():
    res = client.post("/auth/login", json={"email": "nobody@example.com", "password": "wrong"})
    assert res.status_code == 401