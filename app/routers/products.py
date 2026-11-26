from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session, joinedload

from app.core.database import get_db
from app.models.product import Product
from app.schemas.product import ProductDetail, ProductListResponse

router = APIRouter(prefix="/v1/products", tags=["products"])


@router.get("", response_model=ProductListResponse)
def list_products(
    q: str | None = Query(None, description="جستجو در نام محصول"),
    sort: Literal["newest", "price_asc", "price_desc"] = "newest",
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    conditions = []
    if q:
        conditions.append(Product.name.ilike(f"%{q}%"))  # ilike = جستجو بدون حساسیت به حروف

    order = {
        "newest": (Product.created_at.desc(), Product.id.desc()),
        "price_asc": (Product.price.asc(), Product.id.asc()),
        "price_desc": (Product.price.desc(), Product.id.asc()),
    }[sort]

    total = db.scalar(select(func.count()).select_from(Product).where(*conditions))
    products = db.scalars(
        select(Product)
        .where(*conditions)
        .options(joinedload(Product.store))  # غرفه را با همین کوئری می‌آورد
        .order_by(*order)
        .limit(limit)
        .offset((page - 1) * limit)
    ).all()

    return {"items": products, "total": total, "page": page}


@router.get("/{product_id}", response_model=ProductDetail)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = db.scalar(
        select(Product).options(joinedload(Product.store)).where(Product.id == product_id)
    )
    if product is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Product not found")
    return product