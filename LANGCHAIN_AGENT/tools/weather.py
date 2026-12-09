import os 
import requests
from dotenv import load_dotenv 
from langchain_community.tools import tool



load_dotenv()

@tool
def fetch_weather(city:str):
    api_key = os.getenv("OPENWEATHER_API_KEY")
    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    response = requests.get(url, params=params)
    data = response.json()

    return data

