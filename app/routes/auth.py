from fastapi import APIRouter, HTTPException, status

from app.schemas.auth_schema import LoginRequest, TokenResponse
from app.schemas.user_schema import UserCreate, UserResponse
from app.services.user_service import UserService


router = APIRouter(prefix="/auth", tags=["Auth"])

user_service = UserService()


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register(data: UserCreate):
    user = user_service.create_user(data)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email ou username ja cadastrado"
        )

    return user


@router.post("/login", response_model=TokenResponse)
def login(data: LoginRequest):
    user = user_service.authenticate_user(str(data.email), data.senha)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email ou senha invalidos"
        )

    return {
        "access_token": str(user["id"]),
        "token_type": "bearer",
        "user": user
    }
