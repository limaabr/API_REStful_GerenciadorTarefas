# API RESTful – Gerenciador de Tarefas (Pessoa x Tarefa)

## Descrição do Projeto

Este projeto é uma API RESTful desenvolvida com **FastAPI** para gerenciar **Pessoas** e **Tarefas**.

A segunda versão da aplicação evolui a API original (que tratava apenas de tarefas) para um modelo mais completo:

- Introduz a entidade **Pessoa**;
- Implementa o relacionamento **1:N**:
  - **Uma Pessoa pode ter várias Tarefas**;
  - **Cada Tarefa pertence a uma única Pessoa**;
- Organiza a lógica de acesso ao banco em uma camada de **repositórios** (`repositories/`);
- Mantém o banco de dados em um container **PostgreSQL via Docker**.

A API expõe endpoints para:

- **CRUD de Pessoas** (criar, listar, buscar por ID);
- **CRUD de Tarefas** (criar, listar, buscar, atualizar e remover);
- **Listar tarefas de uma pessoa específica**.

---

## Tecnologias Utilizadas

- **Python 3.10+**
- **FastAPI** – framework para construção da API REST.
- **Uvicorn** – servidor ASGI para rodar a aplicação.
- **Pydantic** – validação e tipagem dos dados (schemas).
- **SQLAlchemy** – ORM para mapear classes Python em tabelas do PostgreSQL.
- **PostgreSQL** – banco de dados relacional.
- **Docker** – container do banco de dados.
- **python-dotenv** – leitura das variáveis de ambiente a partir de `.env`.

---

## Estrutura do Projeto

```text
PROJETO_FASTAPI/
├── app/
│   ├── __init__.py
│   ├── database.py       # Conexão com o banco e sessão do SQLAlchemy
│   ├── main.py           # Definição das rotas FastAPI
│   ├── models.py         # Modelos ORM (Pessoa, Tarefa e relacionamento 1:N)
│   ├── schemas.py        # Schemas Pydantic (entrada/saída da API)
│   └── repositories/
│       ├── __init__.py
│       ├── pessoa_repo.py    # Operações de banco para Pessoa
│       └── tarefa_repo.py    # Operações de banco para Tarefa
├── venv/                 # Ambiente virtual (não vai para o Git)
├── .env                  # Configurações locais (não versionado)
├── .gitignore
├── README.md
└── requirements.txt      # Dependências do projeto
```
---

## Como Clonar o Projeto e Rodar na Sua Máquina

### 1. Pré‑requisitos

Antes de começar, é necessário ter instalado:

- Git  
- Python 3.10 ou superior  
- Docker Desktop (ou Docker Engine)  
- WSL 2 configurado (no caso de Windows, para o Docker funcionar corretamente)

### 2. Clonar o Repositório

Em um diretório de sua preferência, executar:

```bash
git clone <URL_DO_REPOSITORIO>
cd API_REStful_GerenciadorTarefas   # ajustar para o nome correto da pasta do repositório
```
### 3. Criar e Ativar o ambiente virtual

No diretório do projeto, executar:

```bash
python -m venv venv
.\venv\Scripts\activate

```
Verificar se o prompt do terminal passa a exibir (venv) no início da linha.

### 4. Instalar as dependâncias
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Subir o Banco de Dados PostgreSQL com Docker
```bash
docker run --name db-tarefas ^
  -e POSTGRES_USER=admin ^
  -e POSTGRES_PASSWORD=admin ^
  -e POSTGRES_DB=tarefas_db ^
  -p 5432:5432 -d postgres
```
No PowerShell, o caractere ^ é opcional e o comando pode ser executado em uma única linha, se desejado.

Quando o container já tiver sido criado anteriormente, iniciar com:

```bash
docker start db-tarefas
```

### 6.Criar o Arquivo .env
Na raiz do projeto, criar um arquivo chamado .env (sem extensão adicional) com o conteúdo:

```bash
DATABASE_URL=postgresql://admin:admin@localhost:5432/tarefas_db
```
Pontos de atenção:

Não inserir espaços ao redor do =.
Manter usuário, senha, host e nome do banco compatíveis com o comando usado para criar o container.

### 7. Executar a Aplicação

Com o ambiente virtual ativo, o container do banco em execução e o arquivo .env criado, executar:

```bash
uvicorn app.main:app --reload
```

### 8. Acessar a Documentação da API

No navegador, acessar:

Swagger UI: http://127.0.0.1:8000/docs
Redoc: http://127.0.0.1:8000/redoc

### 9. Links para Documentações Extras

Roteiro ATV Parte 1: https://docs.google.com/document/d/17_upqHyXRGibWut20ks_iNcrNSaJjk7Ghy2m4llDUpI/edit?usp=sharing
Roteiro ATV Parte 2: https://docs.google.com/document/d/1ZWVBPkwuGWQBX2s2t___JT1JgINK5pfXckd2qdpeg_E/edit?usp=sharing