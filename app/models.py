from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from decimal import Decimal
from typing import Optional
from uuid import UUID, uuid4


def generate_uuid() -> UUID:
    return uuid4()


def current_time() -> datetime:
    return datetime.now(timezone.utc)


@dataclass(slots=True)
class User:
    username: str
    password_hash: str
    pseudonym: str
    id: UUID = field(default_factory=generate_uuid)
    created_at: datetime = field(default_factory=current_time)


@dataclass(slots=True)
class Book:
    title: str
    description: str
    author_id: UUID
    cover_image: Optional[str]
    price: Decimal
    id: UUID = field(default_factory=generate_uuid)
    created_at: datetime = field(default_factory=current_time)
    updated_at: datetime = field(default_factory=current_time)
    published: bool = True

