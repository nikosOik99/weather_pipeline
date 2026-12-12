import psycopg

from src.config import (
    DB_HOST,
    DB_PORT,
    DB_NAME,
    DB_USER,
    DB_PASSWORD,
)


def load_weather_data(records):
    connection = None

    try:
        connection = psycopg.connect(
            host=DB_HOST,
            port=DB_PORT,
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
        )

        insert_query = """
            INSERT INTO weather_forecasts (
                city,
                country,
                latitude,
                longitude,
                timezone,
                forecast_time,
                temperature_c,
                humidity,
                precipitation_mm,
                wind_speed_kmh,
                weather_code
            )
            VALUES (
                %(city)s,
                %(country)s,
                %(latitude)s,
                %(longitude)s,
                %(timezone)s,
                %(forecast_time)s,
                %(temperature_c)s,
                %(humidity)s,
                %(precipitation_mm)s,
                %(wind_speed_kmh)s,
                %(weather_code)s
            )
        """

        with connection.cursor() as cursor:
            cursor.executemany(insert_query, records)

        connection.commit()

        print(f"Successfully loaded {len(records)} records into PostgreSQL.")

    except Exception as error:
        if connection:
            connection.rollback()

        print(f"Error loading data: {error}")
        raise

    finally:
        if connection:
            connection.close()
