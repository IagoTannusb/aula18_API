# Este arquivo faz parte da Camada VIEW (Interface do Usuário).
# Responsabilidade: Executar o loop principal da aplicação e exibir os resultados ao usuário.

import time # Biblioteca para pausar o loop por alguns segundos
import random # Biblioteca para gerar IDs aleatórios de Pokemons
from controller import fetch_pokemon_data, add_pokemon_to_db # Importa as funções do controller

def main():
    """ Função principal que orquestra o fluxo de dados """
    while True: # Loop infinito para coletar Pokemons periodicamente
        pokemon_id = random.randint(1, 350) # Escolhe um ID aleatório (Gerações 1 a 3)
        pokemon_schema = fetch_pokemon_data(pokemon_id) # Tenta buscar e validar os dados (Controller)

        if pokemon_schema: # Se o contrato de dados (Schema) foi satisfeito:
            print(f"Adicionado {pokemon_schema.name} ao banco de dados")
            add_pokemon_to_db(pokemon_schema) # Salva no banco (Controller)
        else: 
            # Se não encontrar o Pokemon ou houver erro na API
            print(f"Não foi possível obter dados para o pokemon com id {pokemon_id}")
        
        # Aguarda 2 segundos antes de buscar o próximo para não sobrecarregar a API
        time.sleep(2)

# Verifica se o script está sendo executado diretamente e chama a função main
if __name__ == "__main__":
    main()
