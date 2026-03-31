    import requests
    from pydantic import BaseModel, ConfigDict

    class PokemonSchema(BaseModel):
        name: str
        type: str

        model_config = ConfigDict(from_attributes=True)

    def pegar_nome_pokemon(id: int) -> PokemonSchema: 
        response = requests.get(f"https://pokeapi.co/api/v2/pokemon/{id}")
        data = response.json()
        data_types = data['types']
    
        type_list = []
        for type_info in data_types:
            type_list.append(type_info['type']['name'])
        
        types = ', '.join(type_list)
        
        return PokemonSchema(name=data['name'], type=types)
    if __name__ == "__main__":
        pokemon1 = pegar_nome_pokemon(20)
        pokemon2 = pegar_nome_pokemon(15)
        pokemon3 = pegar_nome_pokemon(10)

        print(f"Nome: {pokemon1.name} | Tipos: {pokemon1.type}")
        print(f"Nome: {pokemon2.name} | Tipos: {pokemon2.type}")
        print(f"Nome: {pokemon3.name} | Tipos: {pokemon3.type}")