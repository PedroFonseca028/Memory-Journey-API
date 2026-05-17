from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel


class UserResponse(BaseModel):
    id: UUID
    nome: str
    username: str
    email: str
    bio: Optional[str] = None
    fotoPerfil: Optional[str] = None
    criadoEm: datetime
    followersCount: int = 0
    followingCount: int = 0


class UserCreate(BaseModel):
    nome: str
    username: str
    email: str
    senha: str
    bio: Optional[str] = None
    fotoPerfil: Optional[str] = None


class UserUpdate(BaseModel):
    nome: Optional[str] = None
    username: Optional[str] = None
    bio: Optional[str] = None
    fotoPerfil: Optional[str] = None
