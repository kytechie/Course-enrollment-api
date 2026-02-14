from fastapi.testclient import TestClient
from app.main import app  # <-- THIS points to your FastAPI app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "API is running"}

def test_create_user():
    response = client.post("/users", json={
        "name": "Alice",
        "email": "alice@example.com",
        "role": "student"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Alice"
    assert data["role"] == "student"

def test_get_users():
    response = client.get("/users")
    assert response.status_code == 200
    users = response.json()
    assert isinstance(users, list)
