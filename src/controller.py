# Este arquivo é a Camada CONTROLLER (Lógica de Negócio).
# Responsabilidade: Gerenciar a comunicação entre o banco de dados e as fontes externas (API).

import requests # Biblioteca para fazer requisições HTTP para a PokeAPI
from db import SessionLocal, engine, Base # Importa a sessão, a engine e a Base do db.py
from models import Pokemon # Importa o modelo do banco de dados (tabela)
from schema import PokemonSchema # Importa o contrato de dados (Pydantic)

# Cria as tabelas no banco de dados se elas ainda não existirem (usando a engine definida)
Base.metadata.create_all(bind=engine)

def fetch_pokemon_data(pokemon_id: int):
    """ Busca um Pokemon na PokeAPI e valida com o Contrato de Dados (Schema) """
    response = requests.get(f"https://pokeapi.co/api/v2/pokemon/{pokemon_id}")
    if response.status_code == 200:
        data = response.json()
        # Extrai os nomes dos tipos e junta em uma string (ex: "fire, flying")
        types = ', '.join([t['type']['name'] for t in data['types']])
        # Retorna os dados validados pelo nosso contrato (PokemonSchema)
        return PokemonSchema(name=data['name'], type=types)
    return None # Se falhar, retorna nulo

def add_pokemon_to_db(pokemon_schema: PokemonSchema) -> Pokemon:
    """ Recebe os dados validados (Schema) e salva no banco de dados (Model) """
    # Abre uma nova sessão com o banco de dados de forma segura (using 'with')
    with SessionLocal() as db:
        # Converte o Schema (Contrato) para o Model (Banco de Dados)
        db_pokemon = Pokemon(name=pokemon_schema.name, type=pokemon_schema.type)
        db.add(db_pokemon) # Adiciona o objeto à sessão
        db.commit() # Salva as alterações no banco de dados
        db.refresh(db_pokemon) # Atualiza o objeto com os dados gerados pelo banco (como ID)
    return db_pokemon # Retorna o Pokemon salvo
