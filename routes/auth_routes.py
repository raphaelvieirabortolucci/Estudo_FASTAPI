from fastapi import APIRouter

auth_router = APIRouter(prefix="/auth", tags=["auth"]) 

@auth_router.get("/")
async def auth_page():
    """
    Essa é a rota padrão de auth
    """
    return {"mensagem": "Você acessou a rota padrão de autenticação", "autenticado": False}
