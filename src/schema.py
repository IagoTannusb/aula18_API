# Este arquivo define o CONTRATO DE DADOS (Data Contract) da aplicação.
# Responsabilidade: Validar e tipar os dados que entram e saem da lógica de negócio.

from pydantic import BaseModel, ConfigDict # Importa ferramentas do Pydantic para validação

# Define o contrato de como um Pokemon deve ser representado na aplicação
class PokemonSchema(BaseModel):
    name: str # O nome deve ser obrigatoriamente uma string
    type: str # O tipo deve ser obrigatoriamente uma string

    # Configuração para permitir que o Pydantic entenda modelos do SQLAlchemy (objetos Python)
    model_config = ConfigDict(from_attributes=True)
