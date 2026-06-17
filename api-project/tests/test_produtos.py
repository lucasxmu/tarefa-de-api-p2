import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import app, get_db
from database import Base

# Banco SQLite em memória para testes
TEST_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(TEST_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def produto_exemplo(client):
    payload = {
        "nome": "Produto Teste",
        "descricao": "Descrição do produto",
        "preco": 29.99,
        "quantidade": 10
    }
    response = client.post("/produtos/", json=payload)
    return response.json()


# --- Testes de Criação (Create) ---

def test_criar_produto(client):
    payload = {"nome": "Notebook", "descricao": "Notebook gamer", "preco": 4500.0, "quantidade": 5}
    response = client.post("/produtos/", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["nome"] == "Notebook"
    assert data["preco"] == 4500.0
    assert data["quantidade"] == 5
    assert "id" in data


def test_criar_produto_sem_descricao(client):
    payload = {"nome": "Mouse", "preco": 89.90, "quantidade": 20}
    response = client.post("/produtos/", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["nome"] == "Mouse"
    assert data["descricao"] is None


def test_criar_produto_preco_invalido(client):
    payload = {"nome": "Teclado", "preco": -10.0, "quantidade": 5}
    response = client.post("/produtos/", json=payload)
    assert response.status_code == 422


def test_criar_produto_nome_vazio(client):
    payload = {"nome": "", "preco": 50.0, "quantidade": 1}
    response = client.post("/produtos/", json=payload)
    assert response.status_code == 422


# --- Testes de Leitura (Read) ---

def test_listar_produtos_vazio(client):
    response = client.get("/produtos/")
    assert response.status_code == 200
    assert response.json() == []


def test_listar_produtos(client, produto_exemplo):
    response = client.get("/produtos/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["nome"] == "Produto Teste"


def test_buscar_produto_por_id(client, produto_exemplo):
    produto_id = produto_exemplo["id"]
    response = client.get(f"/produtos/{produto_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == produto_id
    assert data["nome"] == "Produto Teste"
    assert data["preco"] == 29.99


def test_buscar_produto_inexistente(client):
    response = client.get("/produtos/9999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Produto não encontrado"


# --- Testes de Atualização (Update) ---

def test_atualizar_produto(client, produto_exemplo):
    produto_id = produto_exemplo["id"]
    payload = {"nome": "Produto Atualizado", "descricao": "Nova descrição", "preco": 49.99, "quantidade": 15}
    response = client.put(f"/produtos/{produto_id}", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["nome"] == "Produto Atualizado"
    assert data["preco"] == 49.99
    assert data["quantidade"] == 15


def test_atualizar_produto_inexistente(client):
    payload = {"nome": "X", "preco": 10.0, "quantidade": 1}
    response = client.put("/produtos/9999", json=payload)
    assert response.status_code == 404


def test_atualizar_produto_dados_invalidos(client, produto_exemplo):
    produto_id = produto_exemplo["id"]
    payload = {"nome": "X", "preco": 0, "quantidade": 1}
    response = client.put(f"/produtos/{produto_id}", json=payload)
    assert response.status_code == 422


# --- Testes de Exclusão (Delete) ---

def test_deletar_produto(client, produto_exemplo):
    produto_id = produto_exemplo["id"]
    response = client.delete(f"/produtos/{produto_id}")
    assert response.status_code == 204


def test_deletar_produto_verifica_remocao(client, produto_exemplo):
    produto_id = produto_exemplo["id"]
    client.delete(f"/produtos/{produto_id}")
    response = client.get(f"/produtos/{produto_id}")
    assert response.status_code == 404


def test_deletar_produto_inexistente(client):
    response = client.delete("/produtos/9999")
    assert response.status_code == 404


# --- Teste da rota raiz ---

def test_root(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()
