from fastapi import APIRouter

router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)

@router.post("/login")
def login():
    return {"token": "fake-jwt"}

@router.post("/register")
def register():
    return {"message": "User registered successfully"}

