import requests

url = 'https://pokeapi.co/api/v2/pokemon'
response = requests.get(url, params={'limit': 20})
data = response.json()

names = []
for pokemon in data['results']:
    names.append(pokemon['name'])

print(names)

name = input('Имя покемона: ')
response = requests.get(f'https://pokeapi.co/api/v2/pokemon/{name}')
pokemon = response.json()

print('Имя:', pokemon['name'])
print('Вес:', pokemon['weight'])
print('Рост:', pokemon['height'])

types = []
for t in pokemon['types']:
    types.append(t['type']['name'])
print('Тип:', types)

abilities = []
for a in pokemon['abilities']:
    abilities.append(a['ability']['name'])
print('Способности:', abilities)