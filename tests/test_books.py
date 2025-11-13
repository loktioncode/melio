from __future__ import annotations

from fastapi.testclient import TestClient

from .utils import auth_headers, register_user


def test_list_books_returns_seeded_data(client: TestClient) -> None:
    response = client.get("/books")
    assert response.status_code == 200
    data = response.json()
    assert data["count"] >= 2
    assert all("title" in book for book in data["items"])


def test_search_books_filters_results(client: TestClient) -> None:
    response = client.get("/books", params={"search": "microservices"})
    assert response.status_code == 200
    data = response.json()
    assert data["count"] == 1
    assert data["items"][0]["title"] == "Microservices in Practice"


def test_create_update_and_unpublish_book_flow(client: TestClient) -> None:
    user = register_user(client, username="frank", password="fiction123", pseudonym="F. Tale")
    headers = auth_headers(client, user["username"], "fiction123")

    create_payload = {
        "title": "API Adventures",
        "description": "Learning FastAPI the fun way",
        "cover_image": "http://example.com/cover.png",
        "price": "15.00",
    }
    create_response = client.post("/books", headers=headers, json=create_payload)
    assert create_response.status_code == 201, create_response.text
    book = create_response.json()

    update_payload = {"description": "Learning FastAPI efficiently", "price": "18.99"}
    update_response = client.put(f"/books/{book['id']}", headers=headers, json=update_payload)
    assert update_response.status_code == 200, update_response.text
    assert update_response.json()["price"] == "18.99"

    delete_response = client.delete(f"/books/{book['id']}", headers=headers)
    assert delete_response.status_code == 200

    detail_response = client.get(f"/books/{book['id']}")
    assert detail_response.status_code == 404


def test_cannot_manage_books_without_token(client: TestClient) -> None:
    payload = {
        "title": "Unauthorized Book",
        "description": "Should not be created",
        "cover_image": None,
        "price": "9.99",
    }
    response = client.post("/books", json=payload)
    assert response.status_code == 401

