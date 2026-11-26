from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import create_access_token, hash_password, verify_password
from app.models.cart import Cart
from app.models.user import User
from app.schemas.auth import LoginRequest, LoginResponse, RegisterRequest, UserResponse

router = APIRouter(prefix="/v1/auth", tags=["auth"])


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register(payload: RegisterRequest, db: Session = Depends(get_db)):
    user = User(username=payload.username, password_hash=hash_password(payload.password))
    user.cart = Cart()  # هر کاربر جدید یک سبد خالی دارد
    db.add(user)
    try:
        db.commit()  # کاربر و سبدش با هم ذخیره می‌شوند (یا هیچ‌کدام)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status.HTTP_409_CONFLICT, "Username already exists")
    db.refresh(user)
    return user


@router.post("/login", response_model=LoginResponse)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    user = db.scalar(select(User).where(User.username == payload.username))
    if user is None or not verify_password(payload.password, user.password_hash):
        # عمداً یک پیام برای هر دو حالت: به مهاجم نمی‌گوییم کدام اشتباه بود
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid username or password")
    return LoginResponse(
        token=create_access_token(user.id),
        user=UserResponse.model_validate(user),
    )