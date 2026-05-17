from uuid import UUID

from fastapi import Header, HTTPException, status


async def get_current_user(
    authorization: str | None = Header(default=None),
    x_user_id: UUID | None = Header(default=None)
):
    user_id = x_user_id

    if authorization:
        scheme, _, token = authorization.partition(" ")

        if scheme.lower() != "bearer" or not token:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Authorization deve usar Bearer token"
            )

        try:
            user_id = UUID(token)
        except ValueError as exc:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token invalido"
            ) from exc

    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Informe Authorization: Bearer <user_id> ou o header X-User-Id"
        )

    return {"id": user_id}
