from __future__ import annotations

from fastapi import Request

from .auth import AuthService
from .storage import BookRepository, UserRepository


def get_user_repo(request: Request) -> UserRepository:
    return request.app.state.user_repo


def get_book_repo(request: Request) -> BookRepository:
    return request.app.state.book_repo


def get_auth_service(request: Request) -> AuthService:
    return request.app.state.auth_service

