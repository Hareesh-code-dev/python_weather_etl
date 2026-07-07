import logging
from src.extract import extract_all_cities
from src.transform import transform_data
from src.load import load_to_sqlite

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def run_pipeline():
    logger.info("Starting Weather ETL pipeline")

    extracted = extract_all_cities()
    if not extracted:
        logger.error("No data extracted. Aborting pipeline.")
        return

    df = transform_data(extracted)
    load_to_sqlite(df)

    logger.info("Weather ETL pipeline completed successfully")


if __name__ == "__main__":
    run_pipeline()