from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.exceptions import InactiveUser, InvalidCredentials, ExistingUser
from app.core.security import verify_password
from app.core.security import hash_password
from app.models.user import User


def get_user_by_phone(db: Session, phone: str) -> User | None:
    return db.scalar(select(User).where(User.phone == phone))


def get_user_by_id(db: Session, user_id: int) -> User | None:
    return db.get(User, user_id)


def authenticate_user(db: Session, phone: str, password: str) -> User:
    user = get_user_by_phone(db, phone)
    if user is None or not verify_password(password, user.password_hash):
        raise InvalidCredentials
    if not user.is_active:
        raise InactiveUser
    return user


def register_user(db: Session, phone: str, password: str) -> User:
    existing_user = get_user_by_phone(db, phone)

    if existing_user:
        raise ExistingUser

    user = User(
        phone=phone,
        password_hash=hash_password(password),
    )

    db.add(user)

    try:
        db.commit()
        db.refresh(user)
    except Exception:
        db.rollback()
        raise

    return user
