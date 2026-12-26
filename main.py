from fastapi import FastAPI # Importa o fastApi para usar na instancia do app

app = FastAPI() # variavel do app

from routes.auth_routes import auth_router
from routes.order_routes import order_router

app.include_router(auth_router)
app.include_router(order_router)


# isso serve para rodar o codigo, tipo o runserver do django, usar no terminal: uvicorn main:app --reload
# O necessario dar instalar para criar um projeto em fast(nao esquecer que fazer o ambiente virtual):
# pip install fastapi uvicorn sqlalchemy passlib[bcrypt] python-jose[cryptography] python-dotenv python-multipart