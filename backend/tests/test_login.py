from fastapi.testclient import TestClient

from backend.model.users_model import users
from backend.service.users_service import create_user
from backend.shs_main import app


client = TestClient(app)


def setup_function() -> None:
    users.clear()


def test_login_accepts_username_and_omits_password() -> None:
    create_user("student@example.com", "student", "plain-password")

    response = client.post(
        "/auth/login",
        json={"login_id": "student", "password": "plain-password"},
    )

    assert response.status_code == 200
    response_user = response.json()["data"]["user"]
    assert response_user["username"] == "student"
    assert "password" not in response_user


def test_login_accepts_email() -> None:
    create_user("student@example.com", "student", "plain-password")

    response = client.post(
        "/auth/login",
        json={
            "login_id": "student@example.com",
            "password": "plain-password",
        },
    )

    assert response.status_code == 200


def test_login_rejects_invalid_credentials() -> None:
    create_user("student@example.com", "student", "plain-password")

    response = client.post(
        "/auth/login",
        json={"login_id": "student", "password": "wrong-password"},
    )

    assert response.status_code == 401
