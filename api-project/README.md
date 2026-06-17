# API REST de Produtos

API REST para gerenciamento de produtos, desenvolvida com **FastAPI** e **PostgreSQL** em container Docker.

---

## Tecnologias

- Python 3.11
- FastAPI
- SQLAlchemy
- PostgreSQL (via Docker)
- Pytest
- Docker & Docker Compose

---

## Estrutura do Projeto

```
api-project/
├── main.py              # Aplicação FastAPI e rotas CRUD
├── database.py          # Configuração do banco de dados
├── models.py            # Modelos SQLAlchemy
├── schemas.py           # Schemas Pydantic
├── requirements.txt     # Dependências Python
├── Dockerfile           # Imagem da aplicação
├── docker-compose.yml   # Orquestração dos containers
└── tests/
    └── test_produtos.py # Testes automatizados
```

---

## Endpoints da API

| Método | Rota                  | Descrição              |
|--------|-----------------------|------------------------|
| GET    | `/`                   | Status da API          |
| POST   | `/produtos/`          | Criar produto          |
| GET    | `/produtos/`          | Listar todos os produtos |
| GET    | `/produtos/{id}`      | Buscar produto por ID  |
| PUT    | `/produtos/{id}`      | Atualizar produto      |
| DELETE | `/produtos/{id}`      | Deletar produto        |

---

## Como Executar a Aplicação

### Pré-requisitos

- [Docker](https://www.docker.com/) instalado
- [Docker Compose](https://docs.docker.com/compose/) instalado

### Passos

1. Clone o repositório:
   ```bash
   git clone <url-do-repositorio>
   cd api-project
   ```

2. Suba os containers:
   ```bash
   docker-compose up --build
   ```

3. Acesse a API em: [http://localhost:8000](http://localhost:8000)

4. Documentação interativa (Swagger): [http://localhost:8000/docs](http://localhost:8000/docs)

### Parar a aplicação

```bash
docker-compose down
```

Para remover também o volume do banco de dados:
```bash
docker-compose down -v
```

---

## Como Executar os Testes

Os testes utilizam **SQLite em memória**, sem necessidade de Docker.

### Pré-requisitos

- Python 3.11+
- pip

### Passos

1. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

2. Execute os testes:
   ```bash
   pytest tests/ -v
   ```

### Exemplo de saída esperada

```
tests/test_produtos.py::test_criar_produto PASSED
tests/test_produtos.py::test_criar_produto_sem_descricao PASSED
tests/test_produtos.py::test_criar_produto_preco_invalido PASSED
tests/test_produtos.py::test_criar_produto_nome_vazio PASSED
tests/test_produtos.py::test_listar_produtos_vazio PASSED
tests/test_produtos.py::test_listar_produtos PASSED
tests/test_produtos.py::test_buscar_produto_por_id PASSED
tests/test_produtos.py::test_buscar_produto_inexistente PASSED
tests/test_produtos.py::test_atualizar_produto PASSED
tests/test_produtos.py::test_atualizar_produto_inexistente PASSED
tests/test_produtos.py::test_atualizar_produto_dados_invalidos PASSED
tests/test_produtos.py::test_deletar_produto PASSED
tests/test_produtos.py::test_deletar_produto_verifica_remocao PASSED
tests/test_produtos.py::test_deletar_produto_inexistente PASSED
tests/test_produtos.py::test_root PASSED
```

---

## Variáveis de Ambiente

| Variável       | Padrão                                              | Descrição                    |
|----------------|-----------------------------------------------------|------------------------------|
| `DATABASE_URL` | `postgresql://postgres:postgres@db:5432/produtos_db` | URL de conexão com o banco   |
