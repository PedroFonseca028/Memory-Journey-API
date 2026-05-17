from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
from uuid import uuid4


class Comment(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    userId: str
    username: str
    texto: str
    data: datetime = Field(default_factory=datetime.utcnow)


class CommentCreate(BaseModel):
    userId: str
    username: str
    texto: str


class Localizacao(BaseModel):
    nome: str
    pais: Optional[str] = None


class PostCreate(BaseModel):
    userId: str
    username: str
    descricao: str
    localizacao: Optional[Localizacao] = None
    imagens: List[str] = Field(default_factory=list)


class PostUpdate(BaseModel):
    descricao: Optional[str] = None
    localizacao: Optional[Localizacao] = None
    imagens: Optional[List[str]] = None


class PostModel(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))

    userId: str
    username: str

    descricao: str

    localizacao: Optional[Localizacao] = None

    imagens: List[str] = Field(default_factory=list)

    likesCount: int = 0

    comentarios: List[Comment] = Field(default_factory=list)

    data: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True
