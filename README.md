# Weather Data Engineering Pipeline

A Python-based data engineering project that extracts weather forecast data from the Open-Meteo API, transforms it, stores it in a PostgreSQL database, and visualizes it through an interactive Streamlit dashboard.

<img width="1916" height="916" alt="image" src="https://github.com/user-attachments/assets/cff76169-bf92-4af1-8e9f-2c4d2a706163" />
<img width="1915" height="913" alt="image" src="https://github.com/user-attachments/assets/7e276459-3b84-4883-9d1f-11da5b22192c" />
<img width="1911" height="914" alt="image" src="https://github.com/user-attachments/assets/a090c8e7-3567-43c7-86c4-f773e974898b" />

## Project Overview

This project implements an ETL (Extract, Transform, Load) pipeline for collecting and analyzing weather forecast data for five Greek cities:

- Heraklion
- Athens
- Patras
- Ioannina
- Thessaloniki

The pipeline retrieves hourly weather forecasts for up to 15 days, processes the API responses, and stores the results in a PostgreSQL database.

An interactive dashboard built with Streamlit and Plotly allows users to explore weather forecasts and compare different cities.

## Architecture

The project follows a simple ETL architecture:

1. **Extract:** Retrieves hourly weather forecast data from the Open-Meteo API for all configured cities.
2. **Transform:** Converts the API responses into structured records and adds city and country information.
3. **Load:** Inserts the transformed records into a PostgreSQL database.
4. **Visualize:** Displays the stored forecast data through an interactive Streamlit dashboard.

```text
Open-Meteo API
      |
      v
   Extract
      |
      v
  Transform
      |
      v
     Load
      |
      v
 PostgreSQL
      |
      v
 Streamlit Dashboard
```

## Technologies Used

- **Python 3.10**
- **Open-Meteo API** – Weather forecast data source
- **PostgreSQL** – Relational database
- **Psycopg** – PostgreSQL database connection
- **Pandas** – Data manipulation
- **Requests** – API requests
- **Streamlit** – Interactive dashboard
- **Plotly** – Data visualization
- **python-dotenv** – Environment variable management
- **Git & GitHub** – Version control

## Project Structure

```text
weather_pipeline/
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── pipeline.py
│   └── dashboard.py
│
├── data/
│   └── raw/
│
├── sql/
│   └── schema.sql
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Weather Data Collected

The pipeline collects the following hourly weather variables:

| Variable | Description | Unit |
|---|---|---|
| temperature_2m | Air temperature at 2 meters | °C |
| relative_humidity_2m | Relative humidity | % |
| precipitation | Precipitation | mm |
| wind_speed_10m | Wind speed at 10 meters | km/h |
| weather_code | Weather condition code | WMO code |

Each database record also includes:

- City name
- Country
- Latitude and longitude
- Timezone
- Forecast timestamp
- Data retrieval timestamp (`fetched_at`)

Raw API responses are saved as JSON files in `data/raw/`.

## Database

The project uses PostgreSQL to store the transformed weather forecast records.

Database name:

```text
weather_db
```

Main table:

```text
weather_forecasts
```

The database stores multiple forecast snapshots. Each pipeline execution inserts new records instead of overwriting previous forecast data.

The dashboard selects the latest available snapshot for each city and forecast timestamp.

## Dashboard Features

The Streamlit dashboard provides interactive weather data visualization.

### Available Filters

- **City Selection:** Select one or multiple cities.
- **Forecast Period:** Choose between 7-day and 15-day forecasts.

### Visualizations

1. **Temperature Forecast:** Hourly temperature trends for the selected cities.
2. **Humidity Forecast:** Hourly relative humidity trends.
3. **Precipitation:** Bar chart displaying hourly precipitation in millimeters.
4. **Wind Speed:** Line chart displaying hourly wind speed in km/h.
5. **Forecast Data Table:** Displays the underlying forecast records.

All charts respond to the selected cities and forecast period.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/USERNAME/weather_pipeline.git
cd weather_pipeline
```

Replace `USERNAME` with your GitHub username.

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a template.

Example:

```dotenv
TIMEZONE=Europe/Athens
FORECAST_DAYS=15

DB_HOST=localhost
DB_PORT=5432
DB_NAME=weather_db
DB_USER=postgres
DB_PASSWORD=your_password
```

Replace `your_password` with your local PostgreSQL password.

### 5. Set Up the Database

Create a PostgreSQL database named:

```text
weather_db
```

Execute the SQL script located at:

```text
sql/schema.sql
```

If the table already exists from an earlier version of the project, apply the required schema migration to add the `city` and `country` columns:

```sql
ALTER TABLE weather_forecasts
ADD COLUMN IF NOT EXISTS city VARCHAR(100),
ADD COLUMN IF NOT EXISTS country VARCHAR(100);
```

### 6. Run the ETL Pipeline

From the project root directory, execute:

```bash
python -m src.pipeline
```

The pipeline will:

- Retrieve weather forecasts for all five cities.
- Save raw API responses as JSON files.
- Transform the data into structured records.
- Insert the records into PostgreSQL.

### 7. Run the Dashboard

Execute:

```bash
streamlit run src/dashboard.py
```

Open the local Streamlit URL:

```text
http://localhost:8501
```

## Configuration

The cities and their geographic coordinates are defined in:

```text
src/config.py
```

The forecast period and database connection settings are managed through the `.env` file.

The default forecast period is 15 days.

## Data Source

Weather forecast data is provided by the Open-Meteo API:

https://open-meteo.com/

## Future Improvements

Potential future enhancements include:

- Allowing users to dynamically search for and add cities through the dashboard.
- Automating scheduled pipeline executions.
- Adding more weather variables and visualizations.
- Improving data quality checks and pipeline logging.
- Deploying the dashboard to a cloud platform.
