import requests

url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"
answer = requests.get(url)
data = answer.json()

print(data)