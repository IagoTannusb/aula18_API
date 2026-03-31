# Este arquivo faz parte da Camada MODEL (Modelagem do Banco).
# Responsabilidade: Definir a estrutura exata das tabelas que serão criadas no banco de dados.

from sqlalchemy import Column, Integer, String, DateTime # Importa tipos de dados do SQLAlchemy
from sqlalchemy.sql import func # Importa funções nativas do banco (como "current_timestamp")
from db import Base # Importa a Base que criamos no arquivo de configuração do banco (db.py)

# Define a classe que será uma tabela no banco de dados
class Pokemon(Base):
    __tablename__ = 'pokemons' # Nome oficial da tabela no SQLite
    
    id = Column(Integer, primary_key=True, index=True) # ID único autoincrementado para cada Pokemon
    name = Column(String) # Coluna para armazenar o nome (ex: "Pikachu")
    type = Column(String) # Coluna para armazenar os tipos concatenados (ex: "Electric")
    created_at = Column(DateTime, default=func.now()) # Data e hora da inserção automática
