from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Request, status

from ..dependencies import get_auth_service, get_user_repo
from ..schemas import LoginRequest, TokenResponse
from ..storage import UserRepository
from ..auth import AuthService

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/token", response_model=TokenResponse)
def login(
    payload: LoginRequest,
    request: Request,
    user_repo: UserRepository = Depends(get_user_repo),
    auth_service: AuthService = Depends(get_auth_service),
) -> TokenResponse:
    user = user_repo.get_by_username(payload.username)
    if not user or not auth_service.verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect username or password")

    token = auth_service.create_access_token(user.id)
    return TokenResponse(access_token=token)

