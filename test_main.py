import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool


from database import get_session
from main import app

@pytest.fixture(name="client")
def client_fixture():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(engine)

    def get_session_override():
        with Session(engine) as session:
              yield session

    app.dependency_overrides[get_session] = get_session_override
    client = TestClient(app)
    yield client
    app.dependency_overrides.clear()

def test_ciclo_completo_personagem(client: TestClient):
    # 1. CRias uma casa 
    resp_casa = client.post(
        "/casas",
        json={"nome": "Stark", "regiao": "Norte", "lema": "O inverno Está Chegando"}
     )
    assert resp_casa.status_code == 201
    casa_id = resp_casa.json()["id"]

# 2. Criar um personagem vinculado á casa
    resp_cria = client.post(
        "/personagens",
        json={
            "nome": "Arya Stark",
            "casa":"Stark",
            "titulo": "Sem Rosto",
            "idade": 18,
            "vivo": True,
            "casa_id": casa_id,
       },
    )
    assert resp_cria.status_code == 201
    personagem_id = resp_cria.json()["id"]

# 3.Buscar pelo ID
    resp_busca = client.get(f"/personagens/{personagem_id}")
    assert resp_busca.status_code == 200
    assert resp_busca.json()["nome"] == "Arya Stark"

# 4 atualizar parcialmente (PUT)
    resp_edita = client.put(f"/personagens/{personagem_id}", json={"idade":19})
    assert resp_edita.status_code ==200
    assert resp_edita.json()["idade"] == 19
    assert resp_edita.json()["nome"] == "Arya Stark"
# 5 Apagar e confirmar que sumiu (DELETE + 404)
    resp_deleta = client.delete(f"/personagens/{personagem_id}")
    assert resp_deleta.status_code == 204
    assert client.get(f"/personagens/{personagem_id}").status_code == 404 
