from fastapi import FastAPI

from app.routes import users, posts, auth

app = FastAPI()

# Registrar rotas
app.include_router(users.router)
app.include_router(posts.router)
app.include_router(auth.router)

# Primeiro acesso (Preparação de Ambiente):
#   Opcional (caso queira separar em um ambiente virtual): 
#       python -m venv venv
#       .\venv\Scripts\activate (se for windows)
#   Instalação de Dependências:
#       pip install fastapi uvicorn


# Se utilizar o ambiente virtual, use o comando .\venv\Scripts\activate primeiro
# Comando de inicio do servidor:
#   uvicorn app.main:app --reload
# Servidor local geralmente iniciado:
#   http://127.0.0.1:8000/docs
