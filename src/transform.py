
def transform_weather_data(all_weather_data):
    transformed_records = []

    for city_data in all_weather_data:
        city = city_data["city"]
        weather_data = city_data["weather"]

        hourly_data = weather_data["hourly"]

        times = hourly_data["time"]
        temperatures = hourly_data["temperature_2m"]
        humidities = hourly_data["relative_humidity_2m"]
        precipitations = hourly_data["precipitation"]
        wind_speeds = hourly_data["wind_speed_10m"]
        weather_codes = hourly_data["weather_code"]

        for i, forecast_time in enumerate(times):
            record = {
                "city": city["name"],
                "country": city["country"],
                "latitude": city["latitude"],
                "longitude": city["longitude"],
                "timezone": weather_data["timezone"],
                "forecast_time": forecast_time,
                "temperature_c": temperatures[i],
                "humidity": humidities[i],
                "precipitation_mm": precipitations[i],
                "wind_speed_kmh": wind_speeds[i],
                "weather_code": weather_codes[i],
            }

            transformed_records.append(record)

    print(f"Transformed {len(transformed_records)} weather records.")

    return transformed_records
