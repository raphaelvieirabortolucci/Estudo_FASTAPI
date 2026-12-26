from fastapi import APIRouter

order_router = APIRouter(prefix="/order", tags=["order"])

@order_router.get("/")
async def home_page():
    """
    Essa é a rota padrão de order, todas as rotas de order requerem autenticação de usuario
    """
    return {"mensagem": "Você acessou a rota de pedidos"}
