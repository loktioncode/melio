from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status

from ..auth import AuthService, get_current_user
from ..dependencies import get_auth_service, get_book_repo, get_user_repo
from ..models import User
from ..schemas import Message, UserCreate, UserRead, UserUpdate
from ..storage import BookRepository, UserRepository

router = APIRouter(prefix="/users", tags=["users"])


def serialize_user(user: User) -> UserRead:
    return UserRead(
        id=user.id,
        username=user.username,
        pseudonym=user.pseudonym,
        created_at=user.created_at,
    )


@router.post("", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def create_user(
    payload: UserCreate,
    user_repo: UserRepository = Depends(get_user_repo),
    auth_service: AuthService = Depends(get_auth_service),
) -> UserRead:
    if user_repo.get_by_username(payload.username):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Username already exists")
    user = User(
        username=payload.username,
        password_hash=auth_service.hash_password(payload.password),
        pseudonym=payload.pseudonym,
    )
    user_repo.add(user)
    return serialize_user(user)


@router.get("/me", response_model=UserRead)
def read_current_user(current_user: User = Depends(get_current_user)) -> UserRead:
    return serialize_user(current_user)


@router.put("/me", response_model=UserRead)
def update_current_user(
    payload: UserUpdate,
    current_user: User = Depends(get_current_user),
    user_repo: UserRepository = Depends(get_user_repo),
    auth_service: AuthService = Depends(get_auth_service),
) -> UserRead:
    new_password_hash = (
        auth_service.hash_password(payload.password) if payload.password else None
    )
    updated = user_repo.update(
        current_user.id,
        password_hash=new_password_hash,
        pseudonym=payload.pseudonym,
    )
    if updated is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return serialize_user(updated)


@router.delete("/me", response_model=Message)
def delete_current_user(
    current_user: User = Depends(get_current_user),
    user_repo: UserRepository = Depends(get_user_repo),
    book_repo: BookRepository = Depends(get_book_repo),
) -> Message:
    removed = user_repo.delete(current_user.id)
    if removed is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    for book in book_repo.list_by_author(current_user.id):
        book_repo.update(book.id, published=False)
    return Message(message="User account deleted")

