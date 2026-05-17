from uuid import UUID

from fastapi import Header, HTTPException, status


async def get_current_user(x_user_id: UUID | None = Header(default=None)):
    if not x_user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Informe o header X-User-Id"
        )

    return {"id": x_user_id}
