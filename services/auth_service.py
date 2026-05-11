from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from core.security import create_access_token, hash_password, verify_password
from repositories.user_repository import UserRepository
from schemas.auth import LoginRequest, TokenResponse
from schemas.user import UserCreate


class AuthService:
    @staticmethod
    def register(db: Session, user_data: UserCreate):
        existing_user = UserRepository.get_by_email(db, user_data.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="E-mail já cadastrado"
            )

        hashed_password = hash_password(user_data.password)
        return UserRepository.create(db, user_data, hashed_password)

    @staticmethod
    def login(db: Session, login_data: LoginRequest) -> TokenResponse:
        user = UserRepository.get_by_email(db, login_data.email)
        if not user or not verify_password(login_data.password, user.password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Credenciais inválidas"
            )

        token = create_access_token({"sub": str(user.id), "email": user.email})
        return TokenResponse(access_token=token)