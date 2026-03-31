import requests

response = requests.get(f"https://pokeapi.co/api/v2/pokemon/15")
data = response.json()
data_types = data['types']  # Supondo que 'data' é o dicionário com os dados do Pokémon
print(data_types)
types_list = []
for type_info in data_types:
    types_list.append(type_info['type']['name'])
    print(types_list)
types = ', '.join(types_list)
print(data['name'], types)
