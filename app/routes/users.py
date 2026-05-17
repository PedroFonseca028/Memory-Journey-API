from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.postgres import get_db
from app.schemas.user_schema import UserCreate, UserResponse
from app.services.user_service import create_user, list_users


router = APIRouter(
    prefix="/users",
    tags=["Users"],
)


@router.get("/", response_model=list[UserResponse])
def listar_usuarios(db: Session = Depends(get_db)):
    return list_users(db)


@router.post("/", response_model=UserResponse, status_code=201)
def criar_usuario(user_data: UserCreate, db: Session = Depends(get_db)):
    return create_user(db, user_data)
