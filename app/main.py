# Arquivo de conecção das rotas (/tarefas) com as funções do crud.py. Ele é o controlador.

from fastapi import FastAPI, Depends, HTTPException                                         # Importação  do FastAPI e ferramentas de erro
from sqlalchemy.orm import Session                                                          # Importação de todos os módulos criados
from app import crud, models, schemas, database

models.Base.metadata.create_all(bind=database.engine)                                       # Cria as tabelas no banco (se não existirem)

app = FastAPI()                                                                             # Inicia o App

# Rota: CRIAR
@app.post("/tarefas/", response_model=schemas.TarefaResponse)
def create_tarefa(tarefa: schemas.TarefaCreate, db: Session = Depends(database.get_db)):
    # Chama a função do arquivo crud.py
    return crud.create_tarefa(db=db, tarefa=tarefa)

# Rota: LER TODAS
@app.get("/tarefas/", response_model=list[schemas.TarefaResponse])
def read_tarefas(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    # Chama a função do arquivo crud.py
    return crud.get_tarefas(db, skip=skip, limit=limit)

# Rota: LER UMA
@app.get("/tarefas/{tarefa_id}", response_model=schemas.TarefaResponse)
def read_tarefa(tarefa_id: int, db: Session = Depends(database.get_db)):
    # Chama a função do arquivo crud.py
    db_tarefa = crud.get_tarefa(db, tarefa_id=tarefa_id)
    if db_tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return db_tarefa

# Rota: ATUALIZAR
@app.put("/tarefas/{tarefa_id}", response_model=schemas.TarefaResponse)
def update_tarefa(tarefa_id: int, tarefa: schemas.TarefaCreate, db: Session = Depends(database.get_db)):
    db_tarefa = crud.update_tarefa(db, tarefa_id, tarefa)
    if db_tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return db_tarefa

# Rota: DELETAR
@app.delete("/tarefas/{tarefa_id}")
def delete_tarefa(tarefa_id: int, db: Session = Depends(database.get_db)):
    # Chama a função do arquivo crud.py
    db_tarefa = crud.delete_tarefa(db, tarefa_id)
    if db_tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return {"mensagem": "Tarefa deletada com sucesso"}