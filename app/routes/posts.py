from fastapi import APIRouter, HTTPException, Query, status
from typing import List

from app.models.post_model import CommentCreate, PostCreate, PostModel, PostUpdate
from app.services.post_service import PostService


router = APIRouter(prefix="/posts", tags=["Posts"])

post_service = PostService()


@router.post("/", response_model=PostModel, status_code=status.HTTP_201_CREATED)
async def criar_post(post: PostCreate):
    return await post_service.create_post(post)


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
    deleted = await post_service.delete_post(post_id)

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
async def curtir_post(post_id: str):
    post = await post_service.like_post(post_id)

    if not post:
        raise HTTPException(status_code=404, detail="Post nao encontrado")

    return post


@router.post("/{post_id}/unlike", response_model=PostModel)
async def descurtir_post(post_id: str):
    post = await post_service.unlike_post(post_id)

    if not post:
        raise HTTPException(status_code=404, detail="Post nao encontrado")

    return post
