# Arquivo de conecção das rotas (/tarefas) com as funções do crud.py. Ele é o controlador.

from fastapi import FastAPI, Depends, HTTPException                                         # Importação  do FastAPI e ferramentas de erro
from sqlalchemy.orm import Session                                                          # Importação de todos os módulos criados
from app import models, schemas, database
from app.repositories import pessoa_repo,  tarefa_repo

models.Base.metadata.create_all(bind=database.engine)                                       # Cria as tabelas no banco (se não existirem)

app = FastAPI()                                                                             # Inicia o App

#---------ROTAS PESSOA

# Rota: CRIAR
@app.post("/pessoas/",response_model=schemas.PessoaResponse)                               # FastAPI valida o JSON com esse schema
def create_pessoa(pessoa: schemas.PessoaCreate, db: Session = Depends(database.get_db)):
    # garantir e-mail único
    pessoa_existente = pessoa_repo.get_pessoa_por_email(db, pessoa.email)
    if pessoa_existente:
        raise HTTPException(status_code=400, detail="E-mail já cadastrado")

    return pessoa_repo.create_pessoa(db, pessoa)

# Rota: Listar pessoas
@app.get("/pessoas/",response_model=list[schemas.PessoaResponse])
def read_pessoas(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    return pessoa_repo.get_pessoas(db, skip=skip, limit=limit)

# Rota: Listar pessoa unica
@app.get("/pessoas/{pessoa_id}", response_model=schemas.PessoaResponse)
def read_pessoa(
    pessoa_id: int,
    db: Session = Depends(database.get_db),
):
    pessoa = pessoa_repo.get_pessoa(db, pessoa_id)
    if pessoa is None:
        raise HTTPException(status_code=404, detail="Pessoa não encontrada")
    return pessoa


#--------ROTAS TAREFA

# Rota: CRIAR
@app.post("/tarefas/", response_model=schemas.TarefaResponse)
def create_tarefa(
    tarefa: schemas.TarefaCreate,
    db: Session = Depends(database.get_db),
):
    # Garante que a pessoa existe antes de criar tarefa
    pessoa = pessoa_repo.get_pessoa(db, tarefa.pessoa_id)
    if pessoa is None:
        raise HTTPException(status_code=400, detail="Pessoa não encontrada")

    return tarefa_repo.create_tarefa(db, tarefa)


# Rota: LER TODAS
@app.get("/tarefas/", response_model=list[schemas.TarefaResponse])
def read_tarefas(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(database.get_db),
):
    return tarefa_repo.get_tarefas(db, skip=skip, limit=limit)


# Rota: LER UMA
@app.get("/tarefas/{tarefa_id}", response_model=schemas.TarefaResponse)
def read_tarefa(
    tarefa_id: int,
    db: Session = Depends(database.get_db),
):
    tarefa = tarefa_repo.get_tarefa(db, tarefa_id)
    if tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return tarefa

# Rota: update de tarefa
@app.put("/tarefas/{tarefa_id}", response_model=schemas.TarefaResponse)
def update_tarefa(
    tarefa_id: int,
    tarefa: schemas.TarefaCreate,
    db: Session = Depends(database.get_db),
):
    # Garante que a pessoa nova (caso tenha mudado o pessoa_id) existe
    pessoa = pessoa_repo.get_pessoa(db, tarefa.pessoa_id)
    if pessoa is None:
        raise HTTPException(status_code=400, detail="Pessoa não encontrada")

    tarefa_atualizada = tarefa_repo.update_tarefa(db, tarefa_id, tarefa)
    if tarefa_atualizada is None:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return tarefa_atualizada


# Rota: DELETAR
@app.delete("/tarefas/{tarefa_id}")
def delete_tarefa(
    tarefa_id: int,
    db: Session = Depends(database.get_db),
):
    tarefa = tarefa_repo.delete_tarefa(db, tarefa_id)
    if tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return {"mensagem": "Tarefa deletada com sucesso"}

#------------ ROTAS ESPECÍFICAS: TAREFAS POR PESSOA

# Rota: Listar tarefas por pessoa
@app.get(
    "/pessoas/{pessoa_id}/tarefas",
    response_model=list[schemas.TarefaResponse],
)
def read_tarefas_por_pessoa(
    pessoa_id: int,
    db: Session = Depends(database.get_db),
):
    pessoa = pessoa_repo.get_pessoa(db, pessoa_id)
    if pessoa is None:
        raise HTTPException(status_code=404, detail="Pessoa não encontrada")

    return tarefa_repo.get_tarefas_por_pessoa(db, pessoa_id)