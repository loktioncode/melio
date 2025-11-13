from __future__ import annotations

from fastapi.testclient import TestClient

from .utils import login, register_user


def test_user_registration_and_login(client: TestClient) -> None:
    user = register_user(client)
    token = login(client, user["username"], "supersecret")
    assert "access_token" in token
    assert token["token_type"] == "bearer"


def test_login_fails_with_wrong_credentials(client: TestClient) -> None:
    response = client.post("/auth/token", json={"username": "alice", "password": "invalid"})
    assert response.status_code == 401


def test_me_requires_authentication(client: TestClient) -> None:
    response = client.get("/users/me")
    assert response.status_code == 401

