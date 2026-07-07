# Python Weather ETL Pipeline

A lightweight, pure-Python ETL pipeline that extracts weather forecast data for 5 Indian cities from the free Open-Meteo API, transforms it into a clean tabular format using pandas, and loads it into a SQLite database.

## Project Purpose
This project demonstrates core data engineering fundamentals without relying on Spark or cloud infrastructure - showcasing clean, production-style Python code suitable for interview take-home assignments and small-scale batch pipelines.

## Architecture
API (Open-Meteo) --> Extract (requests) --> Transform (pandas) --> Load (SQLite)

## Features
- Extract: Fetches daily weather forecasts (max/min temp, precipitation) for 5 cities via REST API, with error handling for failed requests
- Transform: Flattens nested JSON responses into a tidy DataFrame (one row per city per day), adds an ingestion timestamp
- Load: Writes results into a SQLite table (weather_forecast)
- Config-driven: Cities, API settings, and database path are all defined in src/config.yaml - no hardcoded values
- Logging: Every stage logs progress and errors using Python's logging module
- Tested: Unit tests on the transform logic using pytest

## Tech Stack
- Python 3.14
- requests - API calls
- pandas - data transformation
- PyYAML - configuration management
- sqlite3 - lightweight database storage
- pytest - unit testing

## Project Structure
python_weather_etl/
- src/
  - config.yaml       (Cities, API, and DB configuration)
  - extract.py        (API extraction logic)
  - transform.py      (Data flattening and cleaning)
  - load.py           (SQLite loading logic)
- tests/
  - test_transform.py (Unit tests for transform logic)
- data/
  - weather.db        (SQLite output, generated on run, not committed)
- main.py             (Entry point - runs the full pipeline)
- requirements.txt    (Python dependencies)

## How to Run

1. Clone the repository
git clone https://github.com/Hareesh-code-dev/python_weather_etl.git
cd python_weather_etl

2. Install dependencies
python -m pip install -r requirements.txt

3. Run the pipeline
python main.py

4. Run tests
python -m pytest tests/ -v

## Sample Output
Running the pipeline fetches 7-day forecasts for Bengaluru, Mumbai, Delhi, Chennai, and Hyderabad, producing 35 rows (5 cities x 7 days) loaded into data/weather.db.

## Author
Hareesh - Data Engineering portfolio project, transitioning from Finance to Azure Data Engineering.
