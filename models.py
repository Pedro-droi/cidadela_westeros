from typing import Optional
from sqlmodel import SQLModel, Field

class CasaBase(SQLModel):
    nome: str = Field(min_length=1)
    lema: str = Field(min_length=1)
    regiao: str = Field(min_length=1)


class Casa(CasaBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

class CasaCreate(CasaBase):
    pass


class PersonagemBase(SQLModel):
    nome: str = Field(min_length=1)
    casa: str = Field(min_length=1)
    titulo: Optional[str] = None
    idade: int = Field(ge=0)
    vivo: bool =  True
    casa_id: Optional[int] = None

class Personagem(PersonagemBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    casa_id: Optional[int] = Field(default=None, foreign_key="casa.id")

class PersonagemCreate(PersonagemBase):
    pass

class PersonagemUpdate(SQLModel):
    nome: Optional[str] = Field(default=None, min_length=1)
    casa: Optional[str] = Field(default=None, min_length=1)
    titulo: Optional[str] = None
    idade: Optional[int] = Field(default=None, ge=0)
    vivo: Optional[bool] = None
    casa_id: Optional[int] = None

