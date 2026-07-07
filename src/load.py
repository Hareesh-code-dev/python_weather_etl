import sqlite3
import pandas as pd
import logging
import os

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def load_to_sqlite(df, db_path="data/weather.db", table_name="weather_forecast"):
    """
    Load a DataFrame into a SQLite table.
    Replaces the table each run (simple full-refresh load for this project's scope).
    """
    # Ensure the data folder exists
    os.makedirs(os.path.dirname(db_path), exist_ok=True)

    try:
        conn = sqlite3.connect(db_path)
        df.to_sql(table_name, conn, if_exists="replace", index=False)
        conn.close()
        logger.info(f"Loaded {len(df)} rows into '{table_name}' table at {db_path}")
    except Exception as e:
        logger.error(f"Failed to load data into SQLite: {e}")
        raise


if __name__ == "__main__":
    from extract import extract_all_cities
    from transform import transform_data

    extracted = extract_all_cities()
    df = transform_data(extracted)
    load_to_sqlite(df)

    # Quick verification: read back from SQLite
    conn = sqlite3.connect("data/weather.db")
    check_df = pd.read_sql("SELECT * FROM weather_forecast LIMIT 5", conn)
    conn.close()
    print("\nSample rows read back from SQLite:")
    print(check_df)