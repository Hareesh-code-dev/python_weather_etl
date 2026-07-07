import requests
import yaml
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def load_config(config_path="src/config.yaml"):
    """Load YAML config file."""
    with open(config_path, "r") as f:
        config = yaml.safe_load(f)
    return config


def fetch_weather(city, base_url, forecast_days):
    """Fetch daily forecast data for a single city from Open-Meteo API."""
    params = {
        "latitude": city["latitude"],
        "longitude": city["longitude"],
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
        "timezone": "auto",
        "forecast_days": forecast_days
    }

    try:
        response = requests.get(base_url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        logger.info(f"Successfully fetched data for {city['name']}")
        return data
    except requests.exceptions.RequestException as e:
        logger.error(f"Failed to fetch data for {city['name']}: {e}")
        return None


def extract_all_cities(config_path="src/config.yaml"):
    """Loop through all cities in config and fetch their weather data."""
    config = load_config(config_path)
    base_url = config["api"]["base_url"]
    forecast_days = config["api"]["forecast_days"]
    cities = config["cities"]

    results = []
    for city in cities:
        data = fetch_weather(city, base_url, forecast_days)
        if data is not None:
            results.append({"city_name": city["name"], "raw_data": data})

    logger.info(f"Extracted data for {len(results)} out of {len(cities)} cities")
    return results


if __name__ == "__main__":
    extracted = extract_all_cities()
    print(f"\nExtracted {len(extracted)} cities' worth of raw data.")