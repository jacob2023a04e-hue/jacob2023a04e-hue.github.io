from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests

app = FastAPI()

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Maceió
LAT = -9.6658
LON = -35.7353

@app.get("/clima")
def get_clima():
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": LAT,
        "longitude": LON,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code",
        "timezone": "America/Maceio"
    }

    resposta = requests.get(url, params=params)
    dados = resposta.json()
    atual = dados["current"]

    return {
        "cidade": "Maceió",
        "temperatura": atual["temperature_2m"],
        "umidade": atual["relative_humidity_2m"],
        "vento": atual["wind_speed_10m"],
        "hora": atual["time"],
        "codigo": atual["weather_code"]
    }
