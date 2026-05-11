from uuid import UUID
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from api.dependencies import get_db
from schemas.post import PostCreate, PostResponse
from services.post_service import PostService

router = APIRouter(prefix="/posts", tags=["Posts"])


@router.post("/{user_id}", response_model=PostResponse)
def create_post(user_id: UUID, post_data: PostCreate, db: Session = Depends(get_db)):
    return PostService.create_post(db, user_id, post_data)


@router.get("/user/{user_id}", response_model=list[PostResponse])
def list_posts_by_user(user_id: UUID, db: Session = Depends(get_db)):
    return PostService.list_posts_by_user(db, user_id)


@router.delete("/{post_id}", response_model=PostResponse)
def delete_post(post_id: UUID, db: Session = Depends(get_db)):
    return PostService.delete_post(db, post_id)