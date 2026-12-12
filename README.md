
# Weather Pipeline

A simple Python ETL project that retrieves weather forecast data
from the Open-Meteo API and stores it in a PostgreSQL database.

## Project Overview

The pipeline consists of three main steps:

1. Extract: Fetch hourly weather forecast data from Open-Meteo.
2. Transform: Organize and clean the API response.
3. Load: Store the transformed data in PostgreSQL.

## Technologies

- Python
- Open-Meteo API
- PostgreSQL
- Requests
- Psycopg
- Python-dotenv

## Weather Variables

The pipeline retrieves:

- Temperature (°C)
- Relative humidity (%)
- Precipitation (mm)
- Wind speed (km/h)
- Weather code

## Setup

### 1. Clone or download the project

Open the project folder in VS Code.

### 2. Activate the virtual environment

Windows:

    .venv\Scripts\activate

macOS / Linux:

    source .venv/bin/activate

### 3. Install dependencies

    pip install -r requirements.txt

### 4. Configure environment variables

Create a `.env` file and add your API and database settings.

### 5. Create the PostgreSQL database

Create a database named `weather_db`.

### 6. Create the database table

Execute the SQL commands in:

    sql/schema.sql

### 7. Run the pipeline

From the project root directory:

    python -m src.pipeline

## Data Storage

Raw API responses are saved in:

    data/raw/

Transformed weather data is loaded into the PostgreSQL table:

    weather_forecasts
