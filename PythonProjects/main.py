import requests

URL = 'https://api.pokemonbattle.ru/v2'

TOKEN = '98006525843c72026a54bcf84ed786e2'
HEADER = {'Content-Type': 'application/json','trainer_token': TOKEN}
BODY_CREATE = {
    "name": "моисей",
    "photo_id": 22
}
BODY_EXCUSE = {
    "pokemon_id": "378271",
    "name": "Славик",
    "photo_id": 22
}
BODY_catch_pokemons = {
    "pokemon_id": "378271"
}


'''RESPONCE = requests.put(url = f'{URL}/pokemons', headers = HEADER, json = BODY_CREAT)
print(RESPONCE.text)'''

'''RESPONCE_EXCUSE = requests.put(url = f'{URL}/pokemons', headers = HEADER, json = BODY_EXCUSE)
print(RESPONCE.text)'''

RESPONCE_CATCH = requests.post(url = f'{URL}/trainers/add_pokeball', headers = HEADER, json = BODY_EXCUSE)
print(RESPONCE.text)
