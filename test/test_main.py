# test/test_main.py
import pytest
from fastapi.testclient import TestClient
from app.main import app, users, courses, enrollments

client = TestClient(app)

# ----------------------------
# Fixture to reset in-memory data
# ----------------------------
@pytest.fixture(autouse=True)
def reset_data():
    users.clear()
    courses.clear()
    enrollments.clear()
    
    # reset counters in main.py
    from app import main
    main.user_id_counter = 1
    main.course_id_counter = 1
    main.enrollment_id_counter = 1

# ----------------------------
# Tests for Users
# ----------------------------
def test_create_user():
    response = client.post("/users", json={
        "name": "Alice",
        "email": "alice@example.com",
        "role": "student"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert data["name"] == "Alice"

def test_get_users():
    # first create a user
    client.post("/users", json={
        "name": "Bob",
        "email": "bob@example.com",
        "role": "admin"
    })
    response = client.get("/users")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["name"] == "Bob"

# ----------------------------
# Tests for Courses
# ----------------------------
def test_create_course():
    response = client.post("/courses", json={
        "title": "Backend Engineering",
        "code": "BE101"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert data["title"] == "Backend Engineering"

def test_get_courses():
    client.post("/courses", json={"title": "Python", "code": "PY101"})
    response = client.get("/courses")
    data = response.json()
    assert response.status_code == 200
    assert len(data) == 1
    assert data[0]["title"] == "Python"

# ----------------------------
# Tests for Enrollments
# ----------------------------
def test_enroll_student():
    # create a student
    client.post("/users", json={"name": "Alice", "email": "alice@example.com", "role": "student"})
    client.post("/courses", json={"title": "FastAPI", "code": "FA101"})
    
    # enroll student
    response = client.post("/enrollments", json={"user_id": 1, "course_id": 1})
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert data["user_id"] == 1
    assert data["course_id"] == 1

def test_prevent_duplicate_enrollment():
    client.post("/users", json={"name": "Alice", "email": "alice@example.com", "role": "student"})
    client.post("/courses", json={"title": "FastAPI", "code": "FA101"})
    client.post("/enrollments", json={"user_id": 1, "course_id": 1})
    
    # try enrolling again
    response = client.post("/enrollments", json={"user_id": 1, "course_id": 1})
    data = response.json()
    assert "error" in data
    assert data["error"] == "Already enrolled"
