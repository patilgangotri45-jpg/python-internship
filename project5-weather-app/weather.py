import os
import time
import requests
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))
KEY = os.getenv("OPENWEATHER_KEY")
BASE = "https://api.openweathermap.org/data/2.5/"
cache = {}

def fetch(endpoint, city):
    params = {"q": city, "appid": KEY, "units": "metric"}
    try:
        response = requests.get(BASE + endpoint, params=params, timeout=10)
    except requests.RequestException:
        print("Network problem. Check your internet.")
        return None
    if response.status_code == 200:
        return response.json()
    if response.status_code == 404:
        print("City not found.")
    elif response.status_code == 401:
        print("Key not working yet. Check .env or wait a while.")
    else:
        print("Error code:", response.status_code)
    return None

def show_weather(city):
    saved = cache.get(city.lower())
    if saved and time.time() - saved[0] < 600:
        now, later = saved[1], saved[2]
    else:
        now = fetch("weather", city)
        if now is None:
            return
        later = fetch("forecast", city)
        if later is None:
            return
        cache[city.lower()] = (time.time(), now, later)

    print("\nWeather in", now["name"])
    print("Temperature:", now["main"]["temp"], "°C")
    print("Humidity:", now["main"]["humidity"], "%")
    print("Condition:", now["weather"][0]["description"])
    print("\nForecast (UTC time):")
    for item in later["list"][:5]:
        print(item["dt_txt"], "-", item["main"]["temp"], "°C,", item["weather"][0]["description"])

if not KEY:
    print("No API key found in .env")
else:
    while True:
        city = input("\nCity name (or q to quit): ").strip()
        if city.lower() == "q":
            break
        if city:
            show_weather(city)