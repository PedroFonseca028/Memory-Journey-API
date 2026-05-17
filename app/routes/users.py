from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from uuid import UUID

from app.services.user_service import UserService
from app.services.follow_Service import FollowService
from app.schemas.user_schema import UserResponse, UserUpdate
from app.core.auth import get_current_user

router = APIRouter(prefix="/users", tags=["Users"])

user_service = UserService()
follow_service = FollowService()

# GET perfis de usuário
@router.get("/", response_model=list[UserResponse])
def listar_usuarios():
    return user_service.list_users()

# GET perfil do usuário
@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: UUID):
    user = user_service.get_user(user_id)

    if not user:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")

    # busca contadores no Neo4j
    followers_count = follow_service.count_followers(user_id)
    following_count = follow_service.count_following(user_id)

    user["followersCount"] = followers_count
    user["followingCount"] = following_count

    return user


# PUT atualizar usuário
@router.put("/{user_id}", response_model=UserResponse)
async def update_user(
    user_id: UUID,
    data: UserUpdate,
    current_user=Depends(get_current_user)
):
    if str(current_user["id"]) != str(user_id):
        raise HTTPException(status_code=403, detail="Sem permissão")

    updated_user = user_service.update_user(user_id, data)

    return updated_user


# POST seguir usuário
@router.post("/{user_id}/follow", status_code=status.HTTP_204_NO_CONTENT)
async def follow_user(
    user_id: UUID,
    current_user=Depends(get_current_user)
):
    follow_service.follow(current_user["id"], user_id)


# DELETE deixar de seguir
@router.delete("/{user_id}/unfollow", status_code=status.HTTP_204_NO_CONTENT)
async def unfollow_user(
    user_id: UUID,
    current_user=Depends(get_current_user)
):
    follow_service.unfollow(current_user["id"], user_id)


# GET seguidores
@router.get("/{user_id}/followers", response_model=List[UserResponse])
async def get_followers(user_id: UUID):
    followers_ids = follow_service.get_followers(user_id)

    users = user_service.get_users_by_ids(followers_ids)

    return users


# GET seguindo
@router.get("/{user_id}/following", response_model=List[UserResponse])
async def get_following(user_id: UUID):
    following_ids = follow_service.get_following(user_id)

    users = user_service.get_users_by_ids(following_ids)

    return users
