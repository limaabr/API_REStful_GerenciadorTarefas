#Aqui é definido o "formato" dos dados no banco.
#Define como são as tabelas no banco e como elas se relacionam.

from sqlalchemy import Column, Integer, String, Boolean, ForeignKey         # Tipos de dados do SQLAlchemy 
from sqlalchemy.orm import relationship                                     # Importando o relacionamento (cria relacionamento entre tabelas em nível de Python)
from app.database import Base                                               # Base criada no arquivo database.py : classe-mãe das nossas tabelas

                                                                            # Definição de uma Classe que servem de moldes para os objetos.
                                                                            # Ao herdar de (Base),a classe já sabe que é uma tabela SQL
class Tarefa(Base):
    __tablename__ = "tarefas"                                               # Nome da tabela no Banco no Postgres
                                                                            # Atributos da classe viram Colunas no banco
    id = Column(Integer, primary_key=True, index=True)                      # Chave primária
    titulo = Column(String, index=True)
    descricao = Column(String, index=True)
    concluida = Column(Boolean, default=False)

    # Chave estrangeira (FK) apontando para pessoas.id
    pessoa_id = Column(Integer, ForeignKey("pessoas.id"))                   # pessoa_id é o número que identifica o dono da tarefa.

    #relacionamento N..1: cada tarefa pertence a uma(1) pessoa
    pessoa = relationship("Pessoa",back_populates="tarefas")                # cria o atalho tarefa.pessoa no Python (objeto Pessoa). 
                                                                            # classe relacionada é a Pessoa

class Pessoa(Base):                                                         # Nova tabela -> Pessoa
    __tablename__ = "pessoas"                                               # Nome da tabela no Banco no Postgres

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, index=True)
    email = Column(String, unique=True, index=True)

    # relacionamento 1..N: uma pessoa -> várias tarefas                     # não cria coluna no banco mas sim um atalho em Python: (pessoa.tarefas vai retornar uma lista de objetos Tarefa daquela pessoa.)
    tarefas = relationship("Tarefa", back_populates="pessoa")               # nome da classe relacionada 
                                                                            # back... = deve bater com o nome em Tarefa.pessoa
