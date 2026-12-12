
import json
from datetime import datetime
from pathlib import Path

import requests

from src.config import (
    API_URL,
    CITIES,
    TIMEZONE,
    FORECAST_DAYS,
    BASE_DIR,
)


def extract_weather_data():
    all_weather_data = []

    for city in CITIES:
        print(f"Fetching weather data for {city['name']}...")

        params = {
            "latitude": city["latitude"],
            "longitude": city["longitude"],
            "hourly": [
                "temperature_2m",
                "relative_humidity_2m",
                "precipitation",
                "wind_speed_10m",
                "weather_code",
            ],
            "forecast_days": FORECAST_DAYS,
            "timezone": TIMEZONE,
        }

        response = requests.get(API_URL, params=params, timeout=30)
        response.raise_for_status()

        weather_data = response.json()

        # Keep city information together with its API response
        all_weather_data.append({
            "city": city,
            "weather": weather_data,
        })

    # Save all raw responses in one JSON file
    raw_dir = BASE_DIR / "data" / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = raw_dir / f"weather_{timestamp}.json"

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(all_weather_data, file, ensure_ascii=False, indent=4)

    print(f"Raw data saved to: {file_path}")

    return all_weather_data
