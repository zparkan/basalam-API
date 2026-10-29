from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class BookCreate(BaseModel):
    """داده‌ای که کاربر هنگام ساخت کتاب می‌فرستد."""
    title: str = Field(..., min_length=1, max_length=255, examples=["Clean Code"])
    author: str = Field(..., min_length=1, max_length=255, examples=["Robert C. Martin"])
    year: Optional[int] = Field(None, ge=0, le=2100, examples=[2008])


class BookUpdate(BaseModel):
    """برای PATCH: همه‌ی فیلدها اختیاری هستند."""
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    author: Optional[str] = Field(None, min_length=1, max_length=255)
    year: Optional[int] = Field(None, ge=0, le=2100)


class BookResponse(BookCreate):
    """کتابی که به کاربر برمی‌گردانیم (همراه با id)."""
    id: int

    # اجازه می‌دهد از روی شیء SQLAlchemy مستقیم ساخته شود
    model_config = ConfigDict(from_attributes=True)
