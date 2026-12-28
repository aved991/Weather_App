import requests

url = "https://api.open-meteo.com/v1/forecast?latitude=24.82&longitude=93.94&current=temperature_2m,relative_humidity_2m,wind_speed_10m"

response = requests.get(url)

print(response)
data = response.json()
print("Temperature:", data["current"]["temperature_2m"])
print("Humidity:", data["current"]["relative_humidity_2m"])
print("Wind Speed:", data["current"]["wind_speed_10m"])

print(data["results"][0]["name"])
print(data["results"][0]["latitude"])
print(data["results"][0]["longitude"])
print(data["results"][0]["country"])