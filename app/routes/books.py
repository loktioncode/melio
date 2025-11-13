from __future__ import annotations

from typing import Optional
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status

from ..auth import get_current_user
from ..dependencies import get_book_repo, get_user_repo
from ..models import Book, User
from ..schemas import (
    BookCreate,
    BookListResponse,
    BookRead,
    BookUpdate,
    Message,
)
from ..storage import BookRepository, UserRepository

router = APIRouter(prefix="/books", tags=["books"])


def serialize_book(book: Book, author: User) -> BookRead:
    return BookRead(
        id=book.id,
        title=book.title,
        description=book.description,
        cover_image=book.cover_image,
        price=book.price,
        author_id=author.id,
        author_pseudonym=author.pseudonym,
        created_at=book.created_at,
        updated_at=book.updated_at,
    )


@router.get("", response_model=BookListResponse)
def list_books(
    search: Optional[str] = Query(default=None, description="Search across title, description, and author pseudonym"),
    book_repo: BookRepository = Depends(get_book_repo),
    user_repo: UserRepository = Depends(get_user_repo),
) -> BookListResponse:
    books = book_repo.list_published()
    items: list[BookRead] = []
    search_lower = search.lower() if search else None
    for book in books:
        author = user_repo.get(book.author_id)
        if author is None:
            continue
        if search_lower:
            if (
                search_lower not in book.title.lower()
                and search_lower not in book.description.lower()
                and search_lower not in author.pseudonym.lower()
            ):
                continue
        items.append(serialize_book(book, author))
    return BookListResponse(items=items, count=len(items))


@router.get("/{book_id}", response_model=BookRead)
def get_book(
    book_id: UUID,
    book_repo: BookRepository = Depends(get_book_repo),
    user_repo: UserRepository = Depends(get_user_repo),
) -> BookRead:
    book = book_repo.get(book_id)
    if not book or not book.published:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    author = user_repo.get(book.author_id)
    if author is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Author not found")
    return serialize_book(book, author)


@router.get("/mine", response_model=BookListResponse)
def list_my_books(
    current_user: User = Depends(get_current_user),
    book_repo: BookRepository = Depends(get_book_repo),
    user_repo: UserRepository = Depends(get_user_repo),
) -> BookListResponse:
    books = book_repo.list_by_author(current_user.id)
    items = [serialize_book(book, current_user) for book in books]
    return BookListResponse(items=items, count=len(items))


@router.post("", response_model=BookRead, status_code=status.HTTP_201_CREATED)
def create_book(
    payload: BookCreate,
    current_user: User = Depends(get_current_user),
    book_repo: BookRepository = Depends(get_book_repo),
) -> BookRead:
    book = Book(
        title=payload.title,
        description=payload.description,
        cover_image=payload.cover_image,
        price=payload.price,
        author_id=current_user.id,
    )
    book_repo.add(book)
    return serialize_book(book, current_user)


@router.put("/{book_id}", response_model=BookRead)
def update_book(
    book_id: UUID,
    payload: BookUpdate,
    current_user: User = Depends(get_current_user),
    book_repo: BookRepository = Depends(get_book_repo),
    user_repo: UserRepository = Depends(get_user_repo),
) -> BookRead:
    book = book_repo.get(book_id)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    if book.author_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Cannot modify other authors' books")
    update_data = payload.model_dump(exclude_unset=True)
    updated = book_repo.update(book_id, **update_data)
    if updated is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    author = user_repo.get(current_user.id)
    if author is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Author not found")
    return serialize_book(updated, author)


@router.delete("/{book_id}", response_model=Message)
def unpublish_book(
    book_id: UUID,
    current_user: User = Depends(get_current_user),
    book_repo: BookRepository = Depends(get_book_repo),
) -> Message:
    book = book_repo.get(book_id)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    if book.author_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Cannot unpublish other authors' books")
    book_repo.update(book_id, published=False)
    return Message(message="Book unpublished")

