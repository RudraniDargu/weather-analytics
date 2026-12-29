from src.analysis import run_query
from src.pipeline import load, transform

RAW = {
    "time": ["2025-07-01", "2025-07-02", "2025-07-03"],
    "temperature_2m_max": [30.0, 32.0, None],
    "temperature_2m_min": [24.0, 25.0, 24.0],
    "precipitation_sum": [10.0, 0.0, 5.0],
}


def test_transform_drops_incomplete_days():
    assert len(transform("Pune", RAW)) == 2


def test_summary_query(tmp_path):
    db = tmp_path / "test.db"
    load(transform("Pune", RAW), db)
    row = run_query("city_summary", db).iloc[0]
    assert row["avg_max_c"] == 31.0
    assert row["total_rain_mm"] == 10
    assert row["rainy_days"] == 1
