from src.extract import extract_weather_data
from src.transform import transform_weather_data
from src.load import load_weather_data


def run_pipeline():
    print("Starting weather pipeline...")

    raw_data = extract_weather_data()

    transformed_data = transform_weather_data(raw_data)

    load_weather_data(transformed_data)

    print("Weather pipeline completed successfully!")


if __name__ == "__main__":
    run_pipeline()
