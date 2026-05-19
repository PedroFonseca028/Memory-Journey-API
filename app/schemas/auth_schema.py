from pydantic import BaseModel, EmailStr, Field

from app.schemas.user_schema import UserResponse


class LoginRequest(BaseModel):
    email: EmailStr
    senha: str = Field(min_length=6)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse
