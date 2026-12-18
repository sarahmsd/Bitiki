from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.store import Store
from app.models.store_membership import StoreMembership


def create_store(db: Session, user_id: int, name: str) -> Store:
    store = Store(name=name)
    db.add(store)
    db.flush()

    membership = StoreMembership(
        user_id=user_id,
        store_id=store.id,
        role="owner",
    )
    db.add(membership)

    db.commit()
    db.refresh(store)
    return store


def get_user_stores(db: Session, user_id: int) -> list[Store]:
    return db.scalars(
        select(Store)
        .join(StoreMembership)
        .where(
            StoreMembership.user_id == user_id,
            Store.is_active.is_(True),
        )
    ).all()