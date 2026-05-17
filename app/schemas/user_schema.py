from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    username: str = Field(min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(min_length=6)
    bio: str | None = None
    avatar_url: str | None = None


class UserResponse(BaseModel):
    id: UUID
    name: str
    username: str
    email: EmailStr
    bio: str | None = None
    avatar_url: str | None = None
    criado_em: datetime

    model_config = {"from_attributes": True}
