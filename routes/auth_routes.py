from fastapi import APIRouter
from models import Usuario, db
from sqlalchemy.orm import sessionmaker # Importa a funcao necessaria para criar uma sessao no banco de dados


auth_router = APIRouter(prefix="/auth", tags=["auth"]) 

@auth_router.get("/")
async def home_page():
    """
    Essa é a rota padrão de auth
    """
    return {"mensagem": "Você acessou a rota padrão de autenticação", "autenticado": False}

@auth_router.post("/criar_conta")
async def criar_conta(nome: str, email: str, senha: str):

    Session = sessionmaker(bind=db) # Cria a conexão com o banco de dados
    session = Session() # Instancio a conexão em uma sessao do banco

    # Uso a sessao para pegar a tabela usuario e filtrar os usuarios que possui o mesmo email passado no parametro
    # O .first serve para pegar o primeiro usuario com esse parametro e finalizar a consulta 
    usuario = session.query(Usuario).filter(Usuario.email == email).first() 

    # Caso a session aponte que possui um usuario com aquele email, essa condição vai barrar de criar um usuario com o mesmo email
    if usuario:
        # Ja existe um usuario com esse email :0
        return {"mensagem": "Esse usuario ja existe"}
    # Caso não exista um usuario com esse email, cria um novo usuario
    else:
        novo_usuario = Usuario(nome, email, senha) # Crio uma variavel para armazenar as informacoes do noco usuario
        session.add(novo_usuario) # Uso a session para colocar o novo usuario no banco de dados
        session.commit() # Salva o novo usuario no banco de dados
        return {"mensagem": "Usuario cadastrado com sucesso"}