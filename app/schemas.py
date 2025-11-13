from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, Field, field_validator


class Message(BaseModel):
    message: str


class LoginRequest(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=6, max_length=128)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserBase(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    pseudonym: str = Field(..., min_length=3, max_length=50)


class UserCreate(UserBase):
    password: str = Field(..., min_length=6, max_length=128)


class UserRead(UserBase):
    id: UUID
    created_at: datetime


class BookBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: str = Field(..., min_length=1, max_length=2000)
    cover_image: Optional[str] = Field(None, max_length=500)
    price: Decimal = Field(..., gt=0)

    @field_validator("price", mode="after")
    def quantize_price(cls, value: Decimal) -> Decimal:
        return value.quantize(Decimal("0.01"))


class BookCreate(BookBase):
    pass


class BookRead(BookBase):
    id: UUID
    author_id: UUID
    author_pseudonym: str
    created_at: datetime
    updated_at: datetime


class BookListResponse(BaseModel):
    items: list[BookRead]
    count: int

