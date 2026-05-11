from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from repositories.post_repository import PostRepository
from repositories.user_repository import UserRepository
from schemas.post import PostCreate


class PostService:
    @staticmethod
    def create_post(db: Session, user_id, post_data: PostCreate):
        user = UserRepository.get_by_id(db, user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Usuário não encontrado"
            )
        return PostRepository.create(db, user_id, post_data)

    @staticmethod
    def list_posts_by_user(db: Session, user_id):
        return PostRepository.list_by_user(db, user_id)

    @staticmethod
    def delete_post(db: Session, post_id):
        post = PostRepository.soft_delete(db, post_id)
        if not post:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Post não encontrado"
            )
        return post