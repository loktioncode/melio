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


def test_update_user_profile(client: TestClient) -> None:
    user = register_user(client, username="dana", password="passpass", pseudonym="D. Writer")
    headers = auth_headers(client, user["username"], "passpass")
    update_payload = {"pseudonym": "Dana W."}
    response = client.put("/users/me", headers=headers, json=update_payload)
    assert response.status_code == 200, response.text
    assert response.json()["pseudonym"] == "Dana W."


def test_delete_user_unpublishes_books(client: TestClient) -> None:
    user = register_user(client, username="edgar", password="writing123", pseudonym="E. Ink")
    headers = auth_headers(client, user["username"], "writing123")
    create_payload = {
        "title": "Draft Novel",
        "description": "A work in progress",
        "cover_image": None,
        "price": "10.00",
    }
    book_response = client.post("/books", headers=headers, json=create_payload)
    assert book_response.status_code == 201, book_response.text
    book_id = book_response.json()["id"]

    delete_response = client.delete("/users/me", headers=headers)
    assert delete_response.status_code == 200

    # Book should no longer appear in listings
    list_response = client.get("/books")
    books = list_response.json()["items"]
    assert all(book["id"] != book_id for book in books)

