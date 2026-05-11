from fastapi import FastAPI
from api.auth import router as auth_router
from api.users import router as users_router
from api.posts import router as posts_router

app = FastAPI(
    title="Memory Journey API",
    description="Base inicial da API com FastAPI e PostgreSQL",
    version="0.1.0"
)

app.include_router(auth_router)
app.include_router(users_router)
app.include_router(posts_router)


@app.get("/")
def read_root():
    return {"message": "Memory Journey API no ar"}