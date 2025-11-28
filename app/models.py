#Aqui é definido o "formato" dos dados no banco.

from sqlalchemy import Column, Integer, String, Boolean                     # Tipos de dados do SQLAlchemy
from app.database import Base                                               # Base criada no arquivo database.py

                                                                            # Definição de uma Classe que servem de moldes para os objetos.
                                                                            # Ao herdar de (Base),a classe já sabe que é uma tabela SQL
class Tarefa(Base):
    __tablename__ = "tarefas"                                               # Nome da tabela no Postgres
                                                                            # Atributos da classe viram Colunas no banco
    id = Column(Integer, primary_key=True, index=True)                      # Chave primária
    titulo = Column(String, index=True)
    descricao = Column(String, index=True)
    concluida = Column(Boolean, default=False)