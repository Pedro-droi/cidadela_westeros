# API Cidadela de Westeros

API REST desenvolvida em Python com FastAPI, SQLModel e SQLite para gerenciar casas e personagens de Game of Thrones.

## Funcionalidades

* Casas: cadastro (POST /casas) e listagem paginada (GET /casas).
* Personagens: CRUD completo (POST, GET, PUT parcial e DELETE) com vínculo por chave estrangeira (casa_id) e erro 404.
* Testes Automatizados: testes de integração com pytest e banco SQLite em memória.

## Como executar localmente

1. Clone o repositório e entre na pasta:
   git clone https://github.com/Pedro-droi/cidadela_westeros.git
   cd cidadela_westeros

2. Crie e ative o ambiente virtual:
   python3 -m venv venv
   source venv/bin/activate

3. Instale as dependências:
   pip install -r requirements.txt

4. Inicie o servidor:
   uvicorn main:app --reload

5. Acesse no navegador: http://127.0.0.1:8000/docs

## Como rodar os testes

pytest -v
