import requests
from config import API_KEY

BASE_URL = "http://api.weatherapi.com/v1/current.json"

def get_weather(city):
    url = f"{BASE_URL}?key={API_KEY}&q={city}"

    try:
        response = requests.get(url)
        data = response.json()

        if response.status_code == 200:
            return data
        else:
            return None

    except Exception:
        return None