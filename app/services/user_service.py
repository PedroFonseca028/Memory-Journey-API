from uuid import UUID
from app.database.postgres import SessionLocal
from app.models.user_model import User


class UserService:

    def list_users(self) -> list[User]:
        db = SessionLocal()
            
        try:
            return db.query(User).order_by(User.criado_em.desc()).all()
        
        finally:
            db.close()

    def get_user(self, user_id: UUID):
        db = SessionLocal()

        try:
            user = db.query(User).filter(User.id == user_id).first()

            if not user:
                return None

            return {
                "id": user.id,
                "nome": user.nome,
                "username": user.username,
                "email": user.email,
                "bio": user.bio,
                "fotoPerfil": user.foto_perfil,
                "criadoEm": user.criado_em
            }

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

            return {
                "id": user.id,
                "nome": user.nome,
                "username": user.username,
                "email": user.email,
                "bio": user.bio,
                "fotoPerfil": user.foto_perfil,
                "criadoEm": user.criado_em
            }

        finally:
            db.close()

    def get_users_by_ids(self, ids: list):
        db = SessionLocal()

        try:
            users = db.query(User).filter(User.id.in_(ids)).all()

            return [
                {
                    "id": user.id,
                    "nome": user.nome,
                    "username": user.username,
                    "email": user.email,
                    "bio": user.bio,
                    "fotoPerfil": user.foto_perfil,
                    "criadoEm": user.criado_em
                }
                for user in users
            ]

        finally:
            db.close()