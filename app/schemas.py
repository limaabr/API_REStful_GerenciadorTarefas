# Onde é definido o que o usuário pode mandar e o que ele vai receber. (Esses são os “contratos” de entrada e saída da API.)
# Separa o "interno" (banco) do "externo" (API).

from pydantic import BaseModel, EmailStr            # BaseModel é a classe básica do Pydantic para validação :Usado para construir estruturas de dados fáceis de entender 
                                                    # e previsíveis, com verificação de tipos e validação incorporadas.
                                                    # EmailStr ->tipo específico que valida se a string é um e-mail válido.

from typing import List, Optional                   # List é usado pra listar objetos


#--------- PESSOA
class PessoaBase(BaseModel):
    nome: str
    email: EmailStr
class PessoaCreate(PessoaBase):
    pass 
class PessoaResponse(PessoaBase):
    id: int

    class Config:
        orm_mode = True


#--------- TAREFA

class TarefaBase(BaseModel):                        # Classe Base: O comum entre as tarefas.
    titulo: str
    descricao: str
    concluida: bool = False
    pessoa_id: int

class TarefaCreate(TarefaBase):                     # Classe para CRIAR: Herda tudo da Base.
    pass                                            # Poderíamos adicionar campos extras aqui se precisasse.

class TarefaResponse(TarefaBase):                   # Classe para RESPOSTA: O que devolvemos pro usuário.
    id: int                                         # Herda da Base, mas adiciona o ID (que o usuário não manda, o banco gera).

    class Config:                                   # Configuração interna da classe (Nested Class)
        orm_mode = True                             # orm_mode = True ensina o Pydantic a ler dados de Classes do SQLAlchemy,
                                                    # e não apenas de dicionários JSON.

                                                    #obs: O ORM é uma técnica de programação que cria uma camada de software 
                                                    #para conectar objetos de uma aplicação com tabelas em um banco de dados relacional.

class PessoaComTarefas(PessoaResponse):             #se quiser retornar uma pessoa com a lista de tarefas
    tarefas: List[TarefaResponse] = []
