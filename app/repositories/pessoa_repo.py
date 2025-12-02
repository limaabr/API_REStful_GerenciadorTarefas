# Aqui ficam as funções puras.
# Elas Receboem dados de pessoas e salvam no banco.


from sqlalchemy.orm import Session                                                      # Sessão para tipagem (ajuda o editor)
from app import models, schemas                                                         # Modelos (banco) e schemas (validação)


def get_pessoa(db: Session, pessoa_id: int):
    return db.query(models.Pessoa).filter(models.Pessoa.id == pessoa_id).first()

def get_pessoas(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Pessoa).offset(skip).limit(limit).all()

def create_pessoa(db: Session, pessoa: schemas.PessoaCreate):
    db_pessoa = models.Pessoa(**pessoa.dict())                                         # monta objeto Pessoa com dados do schema
    db.add(db_pessoa)                                                                  # adiciona na sessão
    db.commit()                                                                        # grava no banco
    db.refresh(db_pessoa)                                                              # atualiza com dados salvos (id gerado)
    return db_pessoa

def get_pessoa_por_email(db: Session, email: str):
    return db.query(models.Pessoa).filter(models.Pessoa.email == email).first()
