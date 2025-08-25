import requests, json

with open("config/config.json") as f:
    CONFIG = json.load(f)

BASE_URL = CONFIG["base_url"]

def get(endpoint):
    return requests.get(BASE_URL + endpoint)

def post(endpoint, data):
    return requests.post(BASE_URL + endpoint, json=data)

def delete(endpoint):
    return requests.delete(BASE_URL + endpoint)

