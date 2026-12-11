import requests

url = "https://api.jolpi.ca/"


res = requests.get(url)
data = res.json()
print(data)