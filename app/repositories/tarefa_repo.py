# Aqui ficam as funções puras.
# Elas Receboem dados de pessoas e salvam no banco.


from sqlalchemy.orm import Session                                                      # Sessão para tipagem (ajuda o editor)
from app import models, schemas                                                         # Modelos (banco) e schemas (validação)

                                                                                        # Função para LER uma tarefa pelo ID 
def get_tarefa(db: Session, tarefa_id: int):                                            # -> models.Tarefa: Diz que essa função retorna um objeto Tarefa (ajuda visual)
    return db.query(models.Tarefa).filter(models.Tarefa.id == tarefa_id).first()        # Query pura do SQLAlchemy

def get_tarefas(db: Session, skip: int = 0, limit: int = 100):                          # Função para LER todas
    return db.query(models.Tarefa).offset(skip).limit(limit).all()

def create_tarefa(db: Session, tarefa: schemas.TarefaCreate):                           # Função para CRIAR

    db_tarefa = models.Tarefa(**tarefa.dict())                                          # 1. Converte o Schema (Pydantic) para Model (SQLAlchemy)
                                                                                        # **tarefa.dict() desempacota o dicionário. É como passar titulo=x, descricao=y...
    
                                                                                        # 2. Adiciona, Salva e Atualiza
    db.add(db_tarefa)
    db.commit()
    db.refresh(db_tarefa)
    return db_tarefa

def get_tarefas_por_pessoa(db: Session, pessoa_id: int):
    return db.query(models.Tarefa).filter(models.Tarefa.pessoa_id == pessoa_id).all()


def update_tarefa(db: Session, tarefa_id: int, tarefa: schemas.TarefaCreate):           # Função para ATUALIZAR (Update)
                                                                                        # 1. Busca a tarefa existente
    db_tarefa = get_tarefa(db, tarefa_id)
    
                                                                                        # 2. Se não existir, retorna None (para o main.py saber e dar erro 404)
    if db_tarefa is None:
        return None
    
                                                                                        # 3. Atualiza os campos
                                                                                        # Estamos copiando os dados novos para dentro do objeto do banco
    db_tarefa.titulo = tarefa.titulo
    db_tarefa.descricao = tarefa.descricao
    db_tarefa.concluida = tarefa.concluida
    db_tarefa.pessoa_id = tarefa.pessoa_id
    
                                                                                        # 4. Salva
    db.commit()
    db.refresh(db_tarefa)
    return db_tarefa

def delete_tarefa(db: Session, tarefa_id: int):                                         # Função para DELETAR tarefa
    db_tarefa = get_tarefa(db, tarefa_id)
    if db_tarefa:
        db.delete(db_tarefa)
        db.commit()
    return db_tarefa