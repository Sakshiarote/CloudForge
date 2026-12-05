import pytest
from app import create_app
import app.database as database


@pytest.fixture
def client(tmp_path, monkeypatch):
    test_db = str(tmp_path / "test.db")
    monkeypatch.setattr(database, "DATABASE", test_db)

    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_home_route(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.get_json()["message"] == "Welcome to CloudForge Task Manager API"


def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "healthy"


def test_create_task(client):
    response = client.post("/tasks", json={"title": "Learn Docker"})
    assert response.status_code == 201
    assert response.get_json()["title"] == "Learn Docker"


def test_get_tasks(client):
    client.post("/tasks", json={"title": "Learn Python"})

    response = client.get("/tasks")

    assert response.status_code == 200
    assert len(response.get_json()) == 1
    assert response.get_json()[0]["title"] == "Learn Python"


def test_create_task_without_title(client):
    response = client.post("/tasks", json={})
    assert response.status_code == 400
    assert response.get_json()["error"] == "Task title is required"

def test_update_task(client):
    create_response = client.post(
        "/tasks", json={"title": "Learn Docker"}
    )
    task_id = create_response.get_json()["id"]

    response = client.put(
        f"/tasks/{task_id}",
        json={"title": "Master Docker", "completed": True}
    )

    assert response.status_code == 200
    assert response.get_json()["title"] == "Master Docker"
    assert response.get_json()["completed"] == 1


def test_delete_task(client):
    create_response = client.post(
        "/tasks", json={"title": "Temporary task"}
    )
    task_id = create_response.get_json()["id"]

    response = client.delete(f"/tasks/{task_id}")

    assert response.status_code == 200
    assert response.get_json()["message"] == "Task deleted"


def test_update_nonexistent_task(client):
    response = client.put(
        "/tasks/9999",
        json={"title": "Missing task"}
    )

    assert response.status_code == 404
    assert response.get_json()["error"] == "Task not found"
