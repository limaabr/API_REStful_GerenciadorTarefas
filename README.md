### API de Tarefas – FastAPI + PostgreSQL + Docker

Este projeto é uma **API RESTful de gerenciamento de tarefas** (To‑Do List) desenvolvida com **FastAPI**, utilizando **PostgreSQL** como banco de dados rodando em um **container Docker**.  
O objetivo é demonstrar uma arquitetura simples e profissional, com separação de camadas, uso de ORM e documentação automática via Swagger.

### Arquitetura

Camadas principais:

1. **API (FastAPI)**  
   - Recebe requisições HTTP e devolve respostas em JSON.  
   - Expõe rotas REST para criar, listar, atualizar e deletar tarefas.

2. **Validação de Dados (Pydantic / Schemas)**  
   - Garante que os dados recebidos e enviados pela API estejam no formato correto.

3. **Camada de Acesso a Dados (SQLAlchemy / ORM)**  
   - Traduz objetos Python em comandos SQL para o PostgreSQL.  
   - Evita SQL manual e facilita a manutenção.

4. **Banco de Dados (PostgreSQL em Docker)**  
   - Roda isolado em um container `db-tarefas`.  
   - Responsável pela persistência das tarefas.

### Tecnologias Utilizadas

- Python 3.x  
- FastAPI  
- Uvicorn  
- SQLAlchemy  
- Pydantic  
- PostgreSQL  
- Docker / Docker Desktop  
- python-dotenv (variáveis de ambiente)

### Estrutura de Pastas

.
├── .env                  # Variáveis de ambiente (NÃO versionar)
├── .gitignore
├── requirements.txt      # Dependências do projeto
└── app/
    ├── __init__.py
    ├── main.py           # Ponto de entrada da API (rotas)
    ├── database.py       # Conexão com o banco e sessão
    ├── models.py         # Modelos/Tabelas (SQLAlchemy)
    ├── schemas.py        # Schemas de entrada/saída (Pydantic)
    └── repositories/
             ├── __init__.py
             ├── pessoa_repo.py
             ├── tarefa_repo.py
