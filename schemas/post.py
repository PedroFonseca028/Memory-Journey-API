from datetime import date, datetime
from uuid import UUID
from pydantic import BaseModel


class PostCreate(BaseModel):
    title: str
    location: str
    travel_date: date


class PostResponse(BaseModel):
    id: UUID
    user_id: UUID
    title: str
    location: str
    travel_date: date
    created_at: datetime
    deleted_at: datetime | None

    class Config:
        from_attributes = True