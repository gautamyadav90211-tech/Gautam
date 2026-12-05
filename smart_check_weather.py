import requests

url = "https://api.open-meteo.com/v1/forecast"

response = requests.get(url, params=params)

data = response.json()

temperature = data["current"]["temperature_2m"]
time = data["current"]["time"]

print("Temperature:", temperature, "°C")
print("Local time:", time)