from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.models.user import User
from app.schemas.product import ProductCreate, ProductRead
from app.services.product import create_product, get_store_products

router = APIRouter(prefix="/stores/{store_id}/products", tags=["Products"])


@router.post("/", response_model=ProductRead, status_code=status.HTTP_201_CREATED)
def create(
    store_id: int,
    data: ProductCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return create_product(db, current_user.id, store_id, data)
    except PermissionError as exc:
        raise HTTPException(status_code=403, detail=str(exc)) from None


@router.get("/", response_model=list[ProductRead])
def list_products(
    store_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return get_store_products(db, current_user.id, store_id)
    except PermissionError as exc:
        raise HTTPException(status_code=403, detail=str(exc)) from None