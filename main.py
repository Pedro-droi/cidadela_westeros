from contextlib import asynccontextmanager
from fastapi import Depends, FastAPI, HTTPException
from sqlmodel import Session, select

from database import criar_banco_e_tabelas, get_session
from models import Casa, CasaCreate, Personagem, PersonagemCreate, PersonagemUpdate



@asynccontextmanager
async def lifespan(app: FastAPI):
    criar_banco_e_tabelas()
    yield

app = FastAPI(
    title="API Cidadela de westeros",
    lifespan=lifespan,
)

@app.post("/casas", response_model=Casa, status_code=201)
def criar_casa(casa: CasaCreate, session: Session = Depends(get_session)):
    nova_casa = Casa.model_validate(casa)
    session.add(nova_casa)
    session.commit()
    session.refresh(nova_casa)
    return nova_casa


@app.get("/casas")
def listar_casas(
    offset: int = 0,
    limit: int = 10,
    session: Session = Depends(get_session),
):
    return session.exec(select(Casa).offset(offset).limit(limit)).all()

@app.get("/personagens")
def listar_personagens(
    offset: int = 0,
    limit: int = 10,
    session: Session = Depends(get_session),
):
    return session.exec(select(Personagem).offset(offset).limit(limit)).all()


@app.post("/personagens", status_code=201)
def criar_personagem(personagem: PersonagemCreate, session: Session = Depends(get_session)):
    novo = Personagem.model_validate(personagem)
    session.add(novo)
    session.commit()
    session.refresh(novo)
    return novo

@app.get("/personagens/{personagem_id}")
def buscar_personagem(personagem_id: int, session: Session = Depends(get_session)):
    personagem = session.get(Personagem, personagem_id)
    if not personagem:
         raise HTTPException(status_code=404, detail="Personagem não encontrado")
    return personagem
    

@app.put("/personagens/{personagem_id}")
def atualizar_personagem(
    personagem_id: int,
    dados: PersonagemUpdate,
    session: Session = Depends(get_session),
):

    personagem = session.get(Personagem, personagem_id)
    if not personagem:
        raise HTTPException(status_code=404, detail="Personagem não encontrado")
    dados_dict = dados.model_dump(exclude_unset=True)
    personagem.sqlmodel_update(dados_dict)
    session.add(personagem)
    session.commit()
    session.refresh(personagem)
    return personagem

@app.delete("/personagens/{personagem_id}", status_code=204)
def deletar_personagem(personagem_id: int, session: Session = Depends(get_session)):
    personagem = session.get(Personagem, personagem_id)
    if not personagem:
        raise HTTPException(status_code=404, detail="Personagem não encontrado")
    session.delete(personagem)
    session.commit()
