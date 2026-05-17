from hashlib import sha256

from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.user_schema import UserCreate


def _hash_password(password: str) -> str:
    return sha256(password.encode("utf-8")).hexdigest()


def list_users(db: Session) -> list[User]:
    return db.query(User).order_by(User.criado_em.desc()).all()


def create_user(db: Session, user_data: UserCreate) -> User:
    user = User(
        name=user_data.name,
        username=user_data.username,
        email=str(user_data.email),
        password_hash=_hash_password(user_data.password),
        bio=user_data.bio,
        avatar_url=user_data.avatar_url,
    )

    db.add(user)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email ou username ja cadastrado.",
        ) from exc

    db.refresh(user)
    return user
