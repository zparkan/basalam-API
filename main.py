from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from models import Book
from schemas import BookCreate, BookResponse, BookUpdate

# اگر جدول books وجود نداشته باشد، می‌سازد (اگر هست، دست نمی‌زند)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Library API",
    description="سیستم کتابداری با FastAPI و PostgreSQL",
    version="2.0.0",
)


def get_book_or_404(db: Session, book_id: int) -> Book:
    book = db.get(Book, book_id)
    if book is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Book with id {book_id} not found",
        )
    return book


@app.get("/books", response_model=list[BookResponse])
def list_books(db: Session = Depends(get_db)):
    """دریافت لیست همه‌ی کتاب‌ها."""
    return db.scalars(select(Book).order_by(Book.id)).all()


@app.post("/books", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
def create_book(payload: BookCreate, db: Session = Depends(get_db)):
    """اضافه کردن کتاب جدید."""
    book = Book(**payload.model_dump())
    db.add(book)
    db.commit()
    db.refresh(book)  # id ساخته‌شده توسط دیتابیس را می‌گیرد
    return book


@app.get("/books/{book_id}", response_model=BookResponse)
def get_book(book_id: int, db: Session = Depends(get_db)):
    """گرفتن اطلاعات یک کتاب خاص."""
    return get_book_or_404(db, book_id)


@app.patch("/books/{book_id}", response_model=BookResponse)
def update_book(book_id: int, payload: BookUpdate, db: Session = Depends(get_db)):
    """تغییر بخشی از اطلاعات یک کتاب."""
    book = get_book_or_404(db, book_id)
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(book, field, value)
    db.commit()
    db.refresh(book)
    return book


@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int, db: Session = Depends(get_db)):
    """حذف یک کتاب."""
    book = get_book_or_404(db, book_id)
    db.delete(book)
    db.commit()
