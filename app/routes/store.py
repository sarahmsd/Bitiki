from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.models.user import User
from app.schemas.store import StoreCreate, StoreRead
from app.services.store import create_store, get_user_stores

router = APIRouter(prefix="/stores", tags=["Stores"])


@router.post(
    "/",
    response_model=StoreRead,
    status_code=status.HTTP_201_CREATED,
)
def create(
    data: StoreCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return create_store(db, current_user.id, data.name)


@router.get("/", response_model=list[StoreRead])
def list_stores(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_user_stores(db, current_user.id)