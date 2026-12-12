
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
import pandas as pd
import plotly.express as px
import psycopg

from src.config import (
    DB_HOST,
    DB_PORT,
    DB_NAME,
    DB_USER,
    DB_PASSWORD,
)


st.set_page_config(
    page_title="Weather Dashboard",
    page_icon="🌤️",
    layout="wide",
    initial_sidebar_state="auto"
)

st.title("🌤️ Weather Forecast Dashboard")
st.write("Weather forecasts for selected Greek cities.")


@st.cache_data(ttl=300)
def get_weather_data():
    connection = psycopg.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
    )

    query = """
        SELECT DISTINCT ON (
            latitude,
            longitude,
            forecast_time
        )
            city,
            country,
            latitude,
            longitude,
            forecast_time,
            fetched_at,
            temperature_c,
            humidity,
            precipitation_mm,
            wind_speed_kmh,
            weather_code
        FROM weather_forecasts
        ORDER BY
            latitude,
            longitude,
            forecast_time,
            fetched_at DESC
    """

    try:
        df = pd.read_sql_query(query, connection)
    finally:
        connection.close()

    return df


df = get_weather_data()

if df.empty:
    st.warning("No weather data found. Please run the pipeline first.")
    st.stop()


# Prepare data
df["forecast_time"] = pd.to_datetime(df["forecast_time"])
df["city_label"] = df["city"] + ", " + df["country"]

available_cities = sorted(df["city_label"].dropna().unique())


# Sidebar filters
st.sidebar.header("Dashboard Filters")

selected_cities = st.sidebar.multiselect(
    "Select cities",
    options=available_cities,
    default=available_cities,
)

forecast_days = st.sidebar.selectbox(
    "Forecast period",
    options=[7, 15],
    index=1,
    format_func=lambda days: f"{days} days",
)


# Filter data
start_time = df["forecast_time"].min()
end_time = start_time + pd.Timedelta(days=forecast_days)

filtered_df = df[
    (df["city_label"].isin(selected_cities))
    & (df["forecast_time"] < end_time)
].copy()

if filtered_df.empty:
    st.warning("No data available for the selected filters.")
    st.stop()


# Summary metrics
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Selected cities", len(selected_cities))

with col2:
    st.metric("Forecast period", f"{forecast_days} days")

with col3:
    st.metric(
        "Latest forecast update",
        pd.to_datetime(df["fetched_at"].max()).strftime("%d/%m/%Y %H:%M"),
    )


# Temperature chart
st.subheader("🌡️ Temperature Forecast")

temperature_fig = px.line(
    filtered_df,
    x="forecast_time",
    y="temperature_c",
    color="city_label",
    labels={
        "forecast_time": "Date and Time",
        "temperature_c": "Temperature (°C)",
        "city_label": "City",
    },
)

temperature_fig.update_layout(
    hovermode="x unified",
    legend_title="City",
)

st.plotly_chart(temperature_fig, use_container_width=True)

st.space(size='medium')

# Humidity chart
st.subheader("💧 Humidity Forecast")

humidity_fig = px.line(
    filtered_df,
    x="forecast_time",
    y="humidity",
    color="city_label",
    labels={
        "forecast_time": "Date and Time",
        "humidity": "Humidity (%)",
        "city_label": "City",
    },
)

humidity_fig.update_layout(
    hovermode="x unified",
    legend_title="City",
)

st.plotly_chart(humidity_fig, use_container_width=True)

st.space(size='small')
# Precipitation and Wind Speed charts side by side
precipitation_col, wind_col = st.columns(2)

with precipitation_col:

    st.subheader("🌧️ Precipitation")

    precipitation_fig = px.bar(
        filtered_df,
        x="forecast_time",
        y="precipitation_mm",
        color="city_label",
        barmode="group",
        labels={
            "forecast_time": "Date and Time",
            "precipitation_mm": "Precipitation (mm)",
            "city_label": "City",
        },
    )

    precipitation_fig.update_layout(
        hovermode="x unified",
        legend_title="City",
    )

    st.plotly_chart(
        precipitation_fig,
        use_container_width=True,
    )


with wind_col:

    st.subheader("💨 Wind Speed")
    wind_fig = px.line(
        filtered_df,
        x="forecast_time",
        y="wind_speed_kmh",
        color="city_label",
        labels={
            "forecast_time": "Date and Time",
            "wind_speed_kmh": "Wind Speed (km/h)",
            "city_label": "City",
        },
    )

    wind_fig.update_layout(
        hovermode="x unified",
        legend_title="City",
    )

    st.plotly_chart(
        wind_fig,
        use_container_width=True,
    )

st.space(size='small')

# Weather data table
st.subheader("📋 Forecast Data")

display_columns = [
    "city",
    "country",
    "forecast_time",
    "temperature_c",
    "humidity",
    "precipitation_mm",
    "wind_speed_kmh",
    "weather_code",
]

st.dataframe(
    filtered_df[display_columns].sort_values(
        ["city", "forecast_time"]
    ),
    use_container_width=True,
    hide_index=True,
)