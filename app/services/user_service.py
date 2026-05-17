from hashlib import sha256
from uuid import UUID

from sqlalchemy.exc import IntegrityError

from app.database.postgres import SessionLocal
from app.models.user_model import User


class UserService:
    def _hash_password(self, password: str) -> str:
        return sha256(password.encode("utf-8")).hexdigest()

    def _to_response(self, user: User):
        return {
            "id": user.id,
            "nome": user.nome,
            "username": user.username,
            "email": user.email,
            "bio": user.bio,
            "fotoPerfil": user.foto_perfil,
            "criadoEm": user.criado_em
        }

    def list_users(self, skip: int = 0, limit: int = 20):
        db = SessionLocal()

        try:
            users = (
                db.query(User)
                .order_by(User.criado_em.desc())
                .offset(skip)
                .limit(limit)
                .all()
            )

            return [self._to_response(user) for user in users]

        finally:
            db.close()

    def create_user(self, data):
        db = SessionLocal()

        try:
            user = User(
                nome=data.nome,
                username=data.username,
                email=str(data.email),
                senha_hash=self._hash_password(data.senha),
                bio=data.bio,
                foto_perfil=data.fotoPerfil
            )

            db.add(user)
            db.commit()
            db.refresh(user)

            return self._to_response(user)

        except IntegrityError:
            db.rollback()
            return None

        finally:
            db.close()

    def get_user(self, user_id: UUID):
        db = SessionLocal()

        try:
            user = db.query(User).filter(User.id == user_id).first()

            if not user:
                return None

            return self._to_response(user)

        finally:
            db.close()

    def update_user(self, user_id: UUID, data):
        db = SessionLocal()

        try:
            user = db.query(User).filter(User.id == user_id).first()

            if not user:
                return None

            if data.nome is not None:
                user.nome = data.nome

            if data.username is not None:
                user.username = data.username

            if data.bio is not None:
                user.bio = data.bio

            if data.fotoPerfil is not None:
                user.foto_perfil = data.fotoPerfil

            db.commit()
            db.refresh(user)

            return self._to_response(user)

        except IntegrityError:
            db.rollback()
            return None

        finally:
            db.close()

    def delete_user(self, user_id: UUID):
        db = SessionLocal()

        try:
            user = db.query(User).filter(User.id == user_id).first()

            if not user:
                return False

            db.delete(user)
            db.commit()

            return True

        finally:
            db.close()

    def get_users_by_ids(self, ids: list):
        db = SessionLocal()

        try:
            user_ids = [UUID(str(user_id)) for user_id in ids]
            users = db.query(User).filter(User.id.in_(user_ids)).all()

            return [self._to_response(user) for user in users]

        finally:
            db.close()
