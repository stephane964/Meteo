import requests
from config import API_KEY

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def fetch_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric",
        "lang": "fr"
    }

    response = requests.get(BASE_URL, params=params)
    return response.json()