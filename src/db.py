# Este arquivo faz parte da Camada MODEL (Acesso a Dados).
# Responsabilidade: Configurar a conexão com o banco de dados e a engine do SQLAlchemy.

from sqlalchemy import create_engine # Importa a ferramenta que cria a conexão com o banco
from sqlalchemy.ext.declarative import declarative_base # Importa a base para criar as tabelas
from sqlalchemy.orm import sessionmaker # Importa o criador de sessões para interagir com o banco

# Define o endereço do banco de dados (neste caso, um arquivo SQLite local)
SQLALCHEMY_DATABASE_URL = "sqlite:///./pokemon.db"

# Cria a engine de conexão que o SQLAlchemy usará para falar com o banco
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# Cria uma fábrica de sessões. Cada sessão é uma "conversa" aberta com o banco
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Cria a classe Base que todos os nossos modelos (tabelas) irão herdar
Base = declarative_base()
