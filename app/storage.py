from __future__ import annotations

from dataclasses import replace
from datetime import datetime, timezone
from decimal import Decimal
from typing import Iterable, Optional
from uuid import UUID

from .models import Book, User


class UserRepository:
    def __init__(self) -> None:
        self._users: dict[UUID, User] = {}
        self._username_index: dict[str, UUID] = {}

    def add(self, user: User) -> User:
        if user.username in self._username_index:
            raise ValueError("Username already exists")
        self._users[user.id] = user
        self._username_index[user.username] = user.id
        return user

    def get(self, user_id: UUID) -> Optional[User]:
        return self._users.get(user_id)

    def get_by_username(self, username: str) -> Optional[User]:
        user_id = self._username_index.get(username)
        if user_id is None:
            return None
        return self._users.get(user_id)

    def list(self) -> Iterable[User]:
        return self._users.values()

    def update(self, user_id: UUID, *, password_hash: Optional[str] = None, pseudonym: Optional[str] = None) -> Optional[User]:
        user = self._users.get(user_id)
        if user is None:
            return None
        updated = replace(
            user,
            password_hash=password_hash or user.password_hash,
            pseudonym=pseudonym or user.pseudonym,
        )
        self._users[user_id] = updated
        return updated

    def delete(self, user_id: UUID) -> Optional[User]:
        user = self._users.pop(user_id, None)
        if user:
            self._username_index.pop(user.username, None)
        return user


class BookRepository:
    def __init__(self) -> None:
        self._books: dict[UUID, Book] = {}

    def add(self, book: Book) -> Book:
        self._books[book.id] = book
        return book

    def list_published(self) -> list[Book]:
        return [book for book in self._books.values() if book.published]

    def list_by_author(self, author_id: UUID) -> list[Book]:
        return [book for book in self._books.values() if book.author_id == author_id]

    def get(self, book_id: UUID) -> Optional[Book]:
        return self._books.get(book_id)

    def update(
        self,
        book_id: UUID,
        *,
        title: Optional[str] = None,
        description: Optional[str] = None,
        cover_image: Optional[str] = None,
        price: Optional[Decimal] = None,
        published: Optional[bool] = None,
    ) -> Optional[Book]:
        book = self._books.get(book_id)
        if book is None:
            return None
        updated = replace(
            book,
            title=title or book.title,
            description=description or book.description,
            cover_image=cover_image if cover_image is not None else book.cover_image,
            price=price or book.price,
            updated_at=datetime.now(timezone.utc),
            published=published if published is not None else book.published,
        )
        self._books[book_id] = updated
        return updated

    def delete(self, book_id: UUID) -> Optional[Book]:
        return self._books.pop(book_id, None)


def seed_data(user_repo: UserRepository, book_repo: BookRepository, hash_password) -> None:
    if any(True for _ in user_repo.list()):
        return

    demo_users = [
        User(username="alice", password_hash=hash_password("password123"), pseudonym="A. Storyteller"),
        User(username="bob", password_hash=hash_password("password123"), pseudonym="B. Narrator"),
    ]

    for user in demo_users:
        user_repo.add(user)

    sample_books = [
        Book(
            title="The FastAPI Journey",
            description="A developer's tale of building performant APIs.",
            author_id=demo_users[0].id,
            cover_image=None,
            price=Decimal("19.99"),
        ),
        Book(
            title="Microservices in Practice",
            description="Pragmatic guidance on microservice architectures.",
            author_id=demo_users[1].id,
            cover_image=None,
            price=Decimal("24.50"),
        ),
    ]

    for book in sample_books:
        book_repo.add(book)

