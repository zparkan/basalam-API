from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.dependencies import get_current_user
from app.models.product import Product
from app.models.store import Store
from app.models.user import User
from app.schemas.product import ProductCreate, ProductResponse
from app.schemas.store import StoreCreate, StoreResponse

router = APIRouter(prefix="/v1/stores", tags=["stores"])


@router.post("", response_model=StoreResponse, status_code=status.HTTP_201_CREATED)
def create_store(
    payload: StoreCreate,
    current_user: User = Depends(get_current_user),  # بدون توکن: 401
    db: Session = Depends(get_db),
):
    # صاحب غرفه از توکن می‌آید، نه از چیزی که کاربر می‌فرستد (امن‌تر)
    store = Store(
        owner_id=current_user.id,
        name=payload.name,
        description=payload.description,
    )
    db.add(store)
    db.commit()
    db.refresh(store)
    return store


@router.post(
    "/{store_id}/products",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED,
)
def add_product(
    store_id: int,
    payload: ProductCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    store = db.get(Store, store_id)
    if store is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Store not found")
    if store.owner_id != current_user.id:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "You are not the owner of this store")

    product = Product(store_id=store.id, **payload.model_dump())
    db.add(product)
    db.commit()
    db.refresh(product)
    return product