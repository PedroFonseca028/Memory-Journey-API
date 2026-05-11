from sqlalchemy.orm import Session
from models.user import User
from schemas.user import UserCreate


class UserRepository:
    @staticmethod
    def get_by_email(db: Session, email: str) -> User | None:
        return db.query(User).filter(User.email == email).first()

    @staticmethod
    def get_by_id(db: Session, user_id):
        return db.query(User).filter(User.id == user_id).first()

    @staticmethod
    def create(db: Session, user_data: UserCreate, hashed_password: str) -> User:
        user = User(
            name=user_data.name,
            email=user_data.email,
            password=hashed_password,
            avatar_url=user_data.avatar_url,
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        return user