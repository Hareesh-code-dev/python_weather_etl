import pandas as pd
from datetime import datetime, timezone
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def transform_data(extracted_data):
    """
    Flatten raw API responses (list of dicts with city_name + raw_data)
    into a single tidy DataFrame: one row per city per day.
    """
    all_rows = []

    for entry in extracted_data:
        city_name = entry["city_name"]
        daily = entry["raw_data"].get("daily", {})

        dates = daily.get("time", [])
        max_temps = daily.get("temperature_2m_max", [])
        min_temps = daily.get("temperature_2m_min", [])
        precipitation = daily.get("precipitation_sum", [])

        for i in range(len(dates)):
            all_rows.append({
                "city": city_name,
                "date": dates[i],
                "max_temp_c": max_temps[i] if i < len(max_temps) else None,
                "min_temp_c": min_temps[i] if i < len(min_temps) else None,
                "precipitation_mm": precipitation[i] if i < len(precipitation) else None,
            })

    df = pd.DataFrame(all_rows)

    # Add ingestion timestamp
    df["ingested_at"] = datetime.now(timezone.utc).isoformat()

    logger.info(f"Transformed data into {len(df)} rows across {df['city'].nunique()} cities")
    return df


if __name__ == "__main__":
    from extract import extract_all_cities

    extracted = extract_all_cities()
    df = transform_data(extracted)
    print(df.head(10))
    print(f"\nTotal rows: {len(df)}")