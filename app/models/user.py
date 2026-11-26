from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, Integer, Numeric, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

if TYPE_CHECKING:  # فقط برای ادیتور (نمایش خطای الکی نده)
    from app.models.cart import Cart
    from app.models.store import Store


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    wallet_balance: Mapped[Decimal] = mapped_column(Numeric(12, 0), default=0, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    stores: Mapped[list["Store"]] = relationship(back_populates="owner")
    cart: Mapped["Cart"] = relationship(back_populates="user", uselist=False)