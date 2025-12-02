# Cuida da conexão com o Banco

from sqlalchemy import create_engine                                           #Ferramenta para criar o motor de conexão
from sqlalchemy.orm import sessionmaker, declarative_base                      #Ferramentas para criar a sessão (a conversa com o banco)
import os                                                                      #O os e o dotenv para ler o arquivo .env (segurança)
from dotenv import load_dotenv

load_dotenv()                                                                  #Variáveis de .env -> memória do computador

SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL")                            # Pega o endereço do banco que estava escondido no .env (URL do banco definida no .env)
                                                                               # Se não achar, usa um valor padrão (segundo argumento)
engine = create_engine(SQLALCHEMY_DATABASE_URL)                                # Cria a Engine (Motor) que é o coração da conexão: objeto que sabe como abrir conexão com o Postgres

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)    # Cria a "Fábrica de Sessões".
                                                                               # autocommit=False: Não salva nada automático. Você tem que dar .commit() (segurança)
                                                                               # autoflush=False: Não manda pro banco antes de você mandar. 
                                                                               # bind=engine : usa o engine acima

Base = declarative_base()                                                      # Cria a Classe "Base" que será herdada pelos Models (tabelas)
                                                                               # Todos os nossos modelos vão herdar dessa Base para saberem que são tabelas.

def get_db():                                                                  # Função geradora que entrega uma sessão para cada requisição
                                                                               #Função utilitária para pegar o banco.
    db = SessionLocal()                                                        # O 'yield' é um conceito avançado de Python (Generator).
    try:                                                                       # Ele entrega o banco, PAUSA a função, espera a rota usar, e depois continua para fechar.
        yield db
    finally:
        db.close()                                                             # Garante que a conexão fecha mesmo se der erro.