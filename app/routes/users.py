from fastapi import APIRouter, Depends, HTTPException, Query, status
from neo4j.exceptions import Neo4jError, ServiceUnavailable
from typing import List
from uuid import UUID

from app.core.auth import get_current_user
from app.schemas.user_schema import UserCreate, UserResponse, UserUpdate
from app.services.follow_Service import FollowService
from app.services.user_service import UserService


router = APIRouter(prefix="/users", tags=["Users"])

user_service = UserService()
follow_service = FollowService()


def neo4j_unavailable_error():
    return HTTPException(
        status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
        detail=(
            "Neo4j indisponivel. Verifique NEO4J_URI, NEO4J_USERNAME, "
            "NEO4J_PASSWORD, NEO4J_DATABASE e se a instancia Aura esta ativa."
        )
    )


def get_follow_counts(user_id: UUID):
    try:
        return {
            "followersCount": follow_service.count_followers(user_id),
            "followingCount": follow_service.count_following(user_id)
        }
    except (Neo4jError, ServiceUnavailable):
        return {
            "followersCount": 0,
            "followingCount": 0
        }


def add_follow_counts(users: List[dict]):
    for user in users:
        user.update(get_follow_counts(user["id"]))

    return users


@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def criar_usuario(data: UserCreate):
    user = user_service.create_user(data)

    if not user:
        raise HTTPException(
            status_code=400,
            detail="Email ou username ja cadastrado"
        )

    return user


@router.get("/", response_model=List[UserResponse])
def listar_usuarios(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100)
):
    users = user_service.list_users(skip=skip, limit=limit)

    return add_follow_counts(users)


@router.get("/{user_id}", response_model=UserResponse)
async def buscar_usuario(user_id: UUID):
    user = user_service.get_user(user_id)

    if not user:
        raise HTTPException(status_code=404, detail="Usuario nao encontrado")

    user.update(get_follow_counts(user_id))

    return user


@router.put("/{user_id}", response_model=UserResponse)
async def atualizar_usuario(
    user_id: UUID,
    data: UserUpdate,
    current_user=Depends(get_current_user)
):
    if str(current_user["id"]) != str(user_id):
        raise HTTPException(status_code=403, detail="Sem permissao")

    updated_user = user_service.update_user(user_id, data)

    if not updated_user:
        raise HTTPException(
            status_code=404,
            detail="Usuario nao encontrado ou dados ja cadastrados"
        )

    return updated_user


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def deletar_usuario(
    user_id: UUID,
    current_user=Depends(get_current_user)
):
    if str(current_user["id"]) != str(user_id):
        raise HTTPException(status_code=403, detail="Sem permissao")

    if not user_service.get_user(user_id):
        raise HTTPException(status_code=404, detail="Usuario nao encontrado")

    try:
        follow_service.delete_user(user_id)
    except (Neo4jError, ServiceUnavailable) as exc:
        raise neo4j_unavailable_error() from exc

    deleted = user_service.delete_user(user_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Usuario nao encontrado")


@router.post("/{user_id}/follow", status_code=status.HTTP_204_NO_CONTENT)
async def seguir_usuario(
    user_id: UUID,
    current_user=Depends(get_current_user)
):
    if str(current_user["id"]) == str(user_id):
        raise HTTPException(status_code=400, detail="Usuario nao pode seguir a si mesmo")

    if not user_service.get_user(current_user["id"]):
        raise HTTPException(status_code=404, detail="Usuario autenticado nao encontrado")

    if not user_service.get_user(user_id):
        raise HTTPException(status_code=404, detail="Usuario nao encontrado")

    try:
        follow_service.follow(current_user["id"], user_id)
    except (Neo4jError, ServiceUnavailable) as exc:
        raise neo4j_unavailable_error() from exc


@router.delete("/{user_id}/unfollow", status_code=status.HTTP_204_NO_CONTENT)
async def deixar_de_seguir_usuario(
    user_id: UUID,
    current_user=Depends(get_current_user)
):
    if not user_service.get_user(current_user["id"]):
        raise HTTPException(status_code=404, detail="Usuario autenticado nao encontrado")

    if not user_service.get_user(user_id):
        raise HTTPException(status_code=404, detail="Usuario nao encontrado")

    try:
        follow_service.unfollow(current_user["id"], user_id)
    except (Neo4jError, ServiceUnavailable) as exc:
        raise neo4j_unavailable_error() from exc


@router.get("/{user_id}/followers", response_model=List[UserResponse])
async def listar_seguidores(user_id: UUID):
    if not user_service.get_user(user_id):
        raise HTTPException(status_code=404, detail="Usuario nao encontrado")

    try:
        followers_ids = follow_service.get_followers(user_id)
    except (Neo4jError, ServiceUnavailable) as exc:
        raise neo4j_unavailable_error() from exc

    users = user_service.get_users_by_ids(followers_ids)

    return add_follow_counts(users)


@router.get("/{user_id}/following", response_model=List[UserResponse])
async def listar_seguindo(user_id: UUID):
    if not user_service.get_user(user_id):
        raise HTTPException(status_code=404, detail="Usuario nao encontrado")

    try:
        following_ids = follow_service.get_following(user_id)
    except (Neo4jError, ServiceUnavailable) as exc:
        raise neo4j_unavailable_error() from exc

    users = user_service.get_users_by_ids(following_ids)

    return add_follow_counts(users)
