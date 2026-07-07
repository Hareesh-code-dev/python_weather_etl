import sys
import os

# Allow imports from src/ when running pytest from project root
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.transform import transform_data


def make_sample_extracted_data():
    """Helper: builds a minimal fake extracted_data structure for testing,
    mimicking what extract.py would produce - no real API call needed."""
    return [
        {
            "city_name": "TestCity",
            "raw_data": {
                "daily": {
                    "time": ["2026-07-07", "2026-07-08"],
                    "temperature_2m_max": [30.0, 31.5],
                    "temperature_2m_min": [20.0, 21.0],
                    "precipitation_sum": [0.0, 5.2]
                }
            }
        }
    ]


def test_transform_returns_correct_row_count():
    """Each day in the daily arrays should become one row."""
    extracted_data = make_sample_extracted_data()
    df = transform_data(extracted_data)
    assert len(df) == 2


def test_transform_has_expected_columns():
    """Output DataFrame must have all expected columns, including ingested_at."""
    extracted_data = make_sample_extracted_data()
    df = transform_data(extracted_data)
    expected_columns = {"city", "date", "max_temp_c", "min_temp_c", "precipitation_mm", "ingested_at"}
    assert expected_columns.issubset(set(df.columns))


def test_transform_values_are_correct():
    """Spot-check that values are mapped correctly, not just present."""
    extracted_data = make_sample_extracted_data()
    df = transform_data(extracted_data)
    first_row = df.iloc[0]
    assert first_row["city"] == "TestCity"
    assert first_row["date"] == "2026-07-07"
    assert first_row["max_temp_c"] == 30.0
    assert first_row["min_temp_c"] == 20.0
    assert first_row["precipitation_mm"] == 0.0