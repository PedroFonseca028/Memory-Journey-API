from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    avatar_url: str | None = None


class UserResponse(BaseModel):
    id: UUID
    name: str
    email: EmailStr
    avatar_url: str | None
    created_at: datetime

    class Config:
        from_attributes = True