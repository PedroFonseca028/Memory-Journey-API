from fastapi import APIRouter, Depends, HTTPException, Query, status
from neo4j.exceptions import Neo4jError, ServiceUnavailable
from typing import List
from uuid import UUID

from app.core.auth import get_current_user
from app.models.post_model import CommentCreate, PostCreate, PostModel, PostUpdate
from app.services.post_service import PostService
from app.services.user_service import UserService


router = APIRouter(prefix="/posts", tags=["Posts"])

post_service = PostService()
user_service = UserService()


def neo4j_unavailable_error():
    return HTTPException(
        status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
        detail=(
            "Neo4j indisponivel. Verifique NEO4J_URI, NEO4J_USERNAME, "
            "NEO4J_PASSWORD, NEO4J_DATABASE e se a instancia Aura esta ativa."
        )
    )


def validar_usuario(user_id: str):
    try:
        parsed_user_id = UUID(str(user_id))
    except ValueError as exc:
        raise HTTPException(status_code=400, detail="userId invalido") from exc

    user = user_service.get_user(parsed_user_id)

    if not user:
        raise HTTPException(status_code=404, detail="Usuario nao encontrado")

    return user


@router.post("/", response_model=PostModel, status_code=status.HTTP_201_CREATED)
async def criar_post(post: PostCreate):
    validar_usuario(post.userId)

    try:
        return await post_service.create_post(post)
    except (Neo4jError, ServiceUnavailable) as exc:
        raise neo4j_unavailable_error() from exc


@router.get("/", response_model=List[PostModel])
async def listar_posts(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    userId: str | None = None,
    localizacao: str | None = None
):
    return await post_service.list_posts(
        skip=skip,
        limit=limit,
        user_id=userId,
        localizacao=localizacao
    )


@router.get("/{post_id}", response_model=PostModel)
async def buscar_post(post_id: str):
    post = await post_service.get_post(post_id)

    if not post:
        raise HTTPException(status_code=404, detail="Post nao encontrado")

    return post


@router.put("/{post_id}", response_model=PostModel)
async def atualizar_post(post_id: str, data: PostUpdate):
    post = await post_service.update_post(post_id, data)

    if not post:
        raise HTTPException(status_code=404, detail="Post nao encontrado")

    return post


@router.delete("/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
async def deletar_post(post_id: str):
    try:
        deleted = await post_service.delete_post(post_id)
    except (Neo4jError, ServiceUnavailable) as exc:
        raise neo4j_unavailable_error() from exc

    if not deleted:
        raise HTTPException(status_code=404, detail="Post nao encontrado")


@router.post("/{post_id}/comments", response_model=PostModel)
async def comentar_post(post_id: str, comment: CommentCreate):
    post = await post_service.add_comment(post_id, comment)

    if not post:
        raise HTTPException(status_code=404, detail="Post nao encontrado")

    return post


@router.delete("/{post_id}/comments/{comment_id}", response_model=PostModel)
async def deletar_comentario(post_id: str, comment_id: str):
    post = await post_service.delete_comment(post_id, comment_id)

    if not post:
        raise HTTPException(status_code=404, detail="Post nao encontrado")

    return post


@router.post("/{post_id}/like", response_model=PostModel)
async def curtir_post(
    post_id: str,
    current_user=Depends(get_current_user)
):
    validar_usuario(str(current_user["id"]))

    try:
        post = await post_service.like_post(post_id, current_user["id"])
    except (Neo4jError, ServiceUnavailable) as exc:
        raise neo4j_unavailable_error() from exc

    if not post:
        raise HTTPException(status_code=404, detail="Post nao encontrado")

    return post


@router.post("/{post_id}/unlike", response_model=PostModel)
async def descurtir_post(
    post_id: str,
    current_user=Depends(get_current_user)
):
    validar_usuario(str(current_user["id"]))

    try:
        post = await post_service.unlike_post(post_id, current_user["id"])
    except (Neo4jError, ServiceUnavailable) as exc:
        raise neo4j_unavailable_error() from exc

    if not post:
        raise HTTPException(status_code=404, detail="Post nao encontrado")

    return post
