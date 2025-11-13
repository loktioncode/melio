from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status

from ..auth import AuthService, get_current_user
from ..dependencies import get_auth_service, get_user_repo
from ..models import User
from ..schemas import UserCreate, UserRead
from ..storage import UserRepository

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

