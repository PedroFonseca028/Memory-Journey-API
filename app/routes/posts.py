from fastapi import APIRouter

router = APIRouter(
    prefix="/posts",
    tags=["Posts"]
)

@router.get("/")
def listar_posts():
    return [{"id": 1, "titulo": "Viagem"}]