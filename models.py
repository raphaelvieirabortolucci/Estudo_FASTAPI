# Importa a funcao que a conexão com o banco/ Importa a funcao de colunas do alchemy
# Importa os diferentes tipos de dados de colunas do alchemy
from sqlalchemy import create_engine, Column, String, Integer, Float, Boolean, ForeignKey

# Importa a funcao que cria a base do banco
from sqlalchemy.orm import declarative_base 

from sqlalchemy_utils.types import ChoiceType

# Cria a conexão com banco
db =create_engine("sqlite:///database/banco.db")

# Cria a base do banco
Base = declarative_base()

# Cria a class/tables do banco:

""" Importante lembrar:
    O sqlalchemy cria as tabelas no banco com o nome da tabela 
    sendo o nome da classe e com um "s" no final

    estrutura de cada coluna em cada tabela:

    class tabela
        __tablename__ = "novoNome" # Para caso vc queira colocar um nome diferente na sua tabela

        variavelDaColuna = Column("nomeColuna", tipo de dado, parametrosAdicionais)

        sempre que vc for criar um objeto a ser colocado na tabela, o que espera ser passado para criar esse objeto
        def __init__(self...):
        

    COMANDOS PARA AS MIGRATION:
     alembic revision --autogenerate -m "Mensagem da migration" -> faz a migração
     alembic upgrade head -> cria / atualiza o banco de dados de acordo com a migração atual
"""

class Usuario(Base):
    __tablename__ = "usuarios" # serve para vc definir o nome da tabela

    # Cria as colunas da tabela usuario
    id = Column("id", Integer, primary_key=True, autoincrement=True) # Numero inteiro, chave primaria e auto incrementadora
    nome = Column("nome", String) # Texto
    email = Column("email", String, nullable=False) # Texto e não vazio
    senha = Column("senha", String, nullable=False) # Texto e não vazio
    ativo = Column("ativo", Boolean) # True ou False
    admin = Column("admin", Boolean, default=False) # True ou False e valor inicial: False


    def __init__(self, nome, email, senha, ativo=True, admin=False):
        self.nome = nome
        self.email = email
        self.senha = senha
        self.ativo = ativo
        self.admin = admin



class Pedidos(Base):
    __tablename__ = "pedidos"

    # Cria um tupla para armazenar as escolhas dos status de pedidos (usa a tupla pois o choiceTypes so aceita tupla)
    # STATUS_PEDIDOS = (
    # #  (chave, valor) chave -> o que sera armazenado no banco de dados / valor -> o que sera visualizado

    #     ("PENDENTE", "PENDENTE"),
    #     ("CANCELADO", "CANCELADO"),
    #     ("FINALIZADO", "FINALIZADO")
    # )

    id = Column("id", Integer, primary_key=True, autoincrement=True) # Chave primaria
    status = Column("status", String) 
    usuario = Column("usuario", ForeignKey("usuarios.id"))
    preco = Column("preco", Float)

    def __init__(self, usuario, status="PENDENTE", preco=0):
        self.usuario = usuario
        self.status = status
        self.preco = preco
    # itens



class ItemPedidos(Base):
    __tablename__ = "itens_pedido"


    id = Column("id", Integer, primary_key=True, autoincrement=True)
    quantidade = Column("quantidade", Integer)
    sabor = Column("sabor", String)
    tamanho = Column("tamanho", String)
    precoUnitario = Column("preco_unitario", Float)
    pedido = Column("pedido", ForeignKey("pedidos.id"))

    def __init__(self, quantidade, sabor, tamanho, precoUnitario, pedido):
        self.quantidade = quantidade
        self.sabor = sabor
        self.tamanho = tamanho
        self.precoUnitario = precoUnitario
        self.pedido = pedido
# Executar a criação dos metadados do banco ( cria efetivamente o banco de dados)
