from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_get_session():
    response = client.get("/sessions/101")

    assert response.status_code == 200
    assert response.json()["session_id"] == "101"


def test_chat_success():
    response = client.post(
        "/chat",
        json={"message": "Hello FastAPI"}
    )

    assert response.status_code == 200
    assert response.json()["reply"] == "You said: Hello FastAPI"
    assert response.json()["message_length"] == 13


def test_chat_empty_message():
    response = client.post(
        "/chat",
        json={"message": ""}
    )

    assert response.status_code == 422

    error = response.json()["detail"][0]

    assert error["type"] == "string_too_short"
    assert error["msg"] == "String should have at least 1 character"


def test_chat_message_too_long():
    response = client.post(
        "/chat",
        json={"message": "A" * 2001}
    )

    assert response.status_code == 422


def test_model_demo():
    response = client.get("/model-demo")

    assert response.status_code == 200
    assert response.json() == {"message": "Hello FastAPI"}


def test_request_id_header():
    response = client.get("/")

    assert response.status_code == 200
    assert "X-Request-ID" in response.headers
    assert len(response.headers["X-Request-ID"]) == 36