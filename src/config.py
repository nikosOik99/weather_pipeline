
import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

API_URL = "https://api.open-meteo.com/v1/forecast"

TIMEZONE = os.getenv("TIMEZONE", "Europe/Athens")
FORECAST_DAYS = int(os.getenv("FORECAST_DAYS", "15"))

# Cities used by the weather pipeline
CITIES = [
    {
        "name": "Ηράκλειο",
        "country": "Ελλάδα",
        "latitude": 35.3387,
        "longitude": 25.1442,
    },
    {
        "name": "Αθήνα",
        "country": "Ελλάδα",
        "latitude": 37.9838,
        "longitude": 23.7275,
    },
    {
        "name": "Πάτρα",
        "country": "Ελλάδα",
        "latitude": 38.2466,
        "longitude": 21.7346,
    },
    {
        "name": "Ιωάννινα",
        "country": "Ελλάδα",
        "latitude": 39.6650,
        "longitude": 20.8537,
    },
    {
        "name": "Θεσσαλονίκη",
        "country": "Ελλάδα",
        "latitude": 40.6401,
        "longitude": 22.9444,
    },
]

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "5432"))
DB_NAME = os.getenv("DB_NAME", "weather_db")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
