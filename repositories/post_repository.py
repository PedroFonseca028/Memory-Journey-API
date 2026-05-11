from datetime import datetime
from sqlalchemy.orm import Session
from models.post import Post
from schemas.post import PostCreate


class PostRepository:
    @staticmethod
    def create(db: Session, user_id, post_data: PostCreate) -> Post:
        post = Post(
            user_id=user_id,
            title=post_data.title,
            location=post_data.location,
            travel_date=post_data.travel_date,
        )
        db.add(post)
        db.commit()
        db.refresh(post)
        return post

    @staticmethod
    def get_by_id(db: Session, post_id):
        return db.query(Post).filter(Post.id == post_id, Post.deleted_at.is_(None)).first()

    @staticmethod
    def list_by_user(db: Session, user_id):
        return db.query(Post).filter(Post.user_id == user_id, Post.deleted_at.is_(None)).all()

    @staticmethod
    def soft_delete(db: Session, post_id):
        post = db.query(Post).filter(Post.id == post_id, Post.deleted_at.is_(None)).first()
        if not post:
            return None
        post.deleted_at = datetime.utcnow()
        db.commit()
        db.refresh(post)
        return post