import requests

data = requests.get(url="https://api.kanye.rest/")

data.raise_for_status()

data_json = data.json()


print(data_json)