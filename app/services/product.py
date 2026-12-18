from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.product import Product
from app.models.store_membership import StoreMembership


def create_product(
    db: Session,
    user_id: int,
    store_id: int,
    data,
) -> Product:
    membership = db.scalar(
        select(StoreMembership).where(
            StoreMembership.user_id == user_id,
            StoreMembership.store_id == store_id,
        )
    )

    if membership is None:
        raise PermissionError("Accès à cette boutique refusé.")

    product = Product(
        store_id=store_id,
        name=data.name,
        unit=data.unit,
        initial_stock=data.initial_stock,
        current_stock=data.initial_stock,
    )


    db.add(product)
    db.commit()
    db.refresh(product)

    return product


def get_store_products(db: Session, user_id: int, store_id: int):
    membership = db.scalar(
        select(StoreMembership).where(
            StoreMembership.user_id == user_id,
            StoreMembership.store_id == store_id,
        )
    )

    if membership is None:
        raise PermissionError("Accès à cette boutique refusé.")

    return db.scalars(
        select(Product).where(Product.store_id == store_id)
    ).all()