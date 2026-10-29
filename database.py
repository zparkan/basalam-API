import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# مقادیر فایل .env را به متغیرهای محیطی اضافه می‌کند
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError(
        "DATABASE_URL is not set. Copy .env.example to .env and fill it in."
    )

# engine = اتصال اصلی به دیتابیس (یک بار ساخته می‌شود)
engine = create_engine(DATABASE_URL)

# SessionLocal = کارخانه‌ای که برای هر درخواست یک session (گفتگو با دیتابیس) می‌سازد
SessionLocal = sessionmaker(bind=engine, autoflush=False)


class Base(DeclarativeBase):
    """کلاس پایه‌ی همه‌ی مدل‌های (جدول‌های) دیتابیس."""


def get_db():
    """
    Dependency: برای هر درخواست یک session باز می‌کند
    و بعد از پایان درخواست (حتی اگر خطا بدهد) آن را می‌بندد.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
