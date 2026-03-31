import requests
def pegar_nome_pokemon(id: int): 
    response = requests.get(f"https://pokeapi.co/api/v2/pokemon/{id}")
    data = response.json()
    data_types = data['types']
    type_list = []
    for type_info in data_types:
        type_list.append(type_info['type']['name'])
    
    types = ', '.join(type_list)

    print(data['name'], types)
    
pegar_nome_pokemon(20)
pegar_nome_pokemon(15)
pegar_nome_pokemon(10)