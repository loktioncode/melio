from __future__ import annotations

from fastapi.testclient import TestClient

from .utils import auth_headers, register_user


def test_get_current_user_after_registration(client: TestClient) -> None:
    user = register_user(client)
    headers = auth_headers(client, user["username"], "supersecret")
    response = client.get("/users/me", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == user["username"]
    assert data["pseudonym"] == user["pseudonym"]

