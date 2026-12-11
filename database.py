from sqlmodel import SQLModel, create_engine,Session

#1.caminho do arquivo fisico do banco SQLite na pasta do projeto
sqlite_url =  "sqlite:///./westeros.db"

#2. motor de conexão (chek_same_theread=False evita travamento com multiplas requisições)
engine = create_engine(sqlite_url, connect_args={"check_same_thread": False})

#3. Cria as tabelas no arquivo whesteros.db caso ainda não existam
def criar_banco_e_tabelas():
    SQLModel.metadata.create_all(engine)



#4. Abre uma sessão como banco para cada requisiçao e fecha no final
def get_session():
    with Session(engine) as session:
        yield session

