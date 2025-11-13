from __future__ import annotations

from functools import lru_cache
from os import getenv


class Settings:
    """Application configuration values."""

    app_name: str = "Bookstore PoC"
    jwt_secret_key: str
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60

    def __init__(self) -> None:
        self.jwt_secret_key = getenv("JWT_SECRET_KEY", "change-me")


@lru_cache
def get_settings() -> Settings:
    return Settings()

