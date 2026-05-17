from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    nome: str = Field(min_length=2, max_length=100)
    username: str = Field(min_length=3, max_length=50)
    email: EmailStr
    senha: str = Field(min_length=6)
    bio: Optional[str] = None
    fotoPerfil: Optional[str] = None


class UserResponse(BaseModel):
    id: UUID
    nome: str
    username: str
    email: EmailStr
    bio: Optional[str] = None
    fotoPerfil: Optional[str] = None
    criadoEm: datetime
    followersCount: int = 0
    followingCount: int = 0


class UserUpdate(BaseModel):
    nome: Optional[str] = Field(default=None, min_length=2, max_length=100)
    username: Optional[str] = Field(default=None, min_length=3, max_length=50)
    bio: Optional[str] = None
    fotoPerfil: Optional[str] = None
