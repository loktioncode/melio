from __future__ import annotations

from fastapi.testclient import TestClient


def register_user(
    client: TestClient,
    username: str = "charlie",
    password: str = "supersecret",
    pseudonym: str = "C. Author",
) -> dict:
    payload = {"username": username, "password": password, "pseudonym": pseudonym}
    response = client.post("/users", json=payload)
    assert response.status_code == 201, response.text
    return response.json()


def login(client: TestClient, username: str, password: str) -> dict:
    response = client.post("/auth/token", json={"username": username, "password": password})
    assert response.status_code == 200, response.text
    return response.json()


def auth_headers(client: TestClient, username: str, password: str) -> dict[str, str]:
    token = login(client, username, password)["access_token"]
    return {"Authorization": f"Bearer {token}"}

