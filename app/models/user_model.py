from sqlalchemy import Column, String, Text, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
import uuid

from app.database.postgres import Base


class User(Base):
    __tablename__ = "users"

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    nome = Column(
        "name",
        String(100),
        nullable=False
    )

    username = Column(
        String(50),
        unique=True,
        nullable=False
    )

    email = Column(
        String(150),
        unique=True,
        nullable=False
    )

    senha_hash = Column(
        "password_hash",
        Text,
        nullable=False
    )

    bio = Column(
        Text,
        nullable=True
    )

    foto_perfil = Column(
        "avatar_url",
        Text,
        nullable=True
    )

    criado_em = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
