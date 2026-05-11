from fastapi import APIRouter

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.get("/")
def listar_usuarios():
    return [{"id": 1, "nome": "João"}]

@router.post("/")
def criar_usuario():
    return {"msg": "Usuário criado"}