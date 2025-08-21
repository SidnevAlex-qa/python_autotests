import requests
import pytest

URL = 'https://api.pokemonbattle.ru/v2'

TOKEN = '98006525843c72026a54bcf84ed786e2'
HEADER = {'Content-Type': 'application/json','trainer_token': TOKEN}
TRAINER_ID = '40950' 

def test_GETtrainers_status_code_200():
    RESPONCE = requests.get(url = f'{URL}/trainers')
    assert RESPONCE.status_code == 200
    

def test_GETtrainers_nametrainer():
    RESPONCE_GET = requests.get(url = f'{URL}/trainers', params = {'trainer_id': TRAINER_ID})
    assert RESPONCE_GET.json()["data"][0]["trainer_name"] == 'Наир'
    