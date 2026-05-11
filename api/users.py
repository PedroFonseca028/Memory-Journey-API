from uuid import UUID
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from api.dependencies import get_db
from schemas.user import UserResponse
from services.user_service import UserService

router = APIRouter(prefix="/users", tags=["Usuários"])


@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: UUID, db: Session = Depends(get_db)):
    return UserService.get_user_by_id(db, user_id)