from __future__ import annotations

from fastapi import APIRouter

from .auth import router as auth_router
from .books import router as books_router
from .users import router as users_router

api_router = APIRouter()
api_router.include_router(auth_router)
api_router.include_router(users_router)
api_router.include_router(books_router)

