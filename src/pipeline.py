"""ETL: Open-Meteo REST API -> pandas cleaning -> SQLite."""
import sqlite3
from datetime import date, timedelta
from pathlib import Path

import pandas as pd
import requests

API_URL = "https://archive-api.open-meteo.com/v1/archive"
DB_PATH = Path("data/weather.db")
CITIES = {
    "Delhi": (28.61, 77.21),
    "Mumbai": (19.08, 72.88),
    "Bengaluru": (12.97, 77.59),
    "Chennai": (13.08, 80.27),
    "Kolkata": (22.57, 88.36),
    "Pune": (18.52, 73.86),
}
COLUMNS = {
    "time": "day",
    "temperature_2m_max": "temp_max",
    "temperature_2m_min": "temp_min",
    "precipitation_sum": "rain_mm",
}


def extract(city, start, end):
    """Fetch daily weather for one city."""
    lat, lon = CITIES[city]
    params = {
        "latitude": lat,
        "longitude": lon,
        "start_date": start.isoformat(),
        "end_date": end.isoformat(),
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
        "timezone": "Asia/Kolkata",
    }
    response = requests.get(API_URL, params=params, timeout=30)
    response.raise_for_status()
    return response.json()["daily"]


def transform(city, raw):
    """Rename columns, fix types and drop incomplete days."""
    df = pd.DataFrame(raw).rename(columns=COLUMNS)
    df = df.dropna().drop_duplicates(subset="day")
    df["day"] = pd.to_datetime(df["day"]).dt.strftime("%Y-%m-%d")
    df.insert(0, "city", city)
    return df


def load(df, db_path=DB_PATH):
    """Replace the weather table so that re-runs never duplicate rows."""
    db_path.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(db_path)
    with con:
        df.to_sql("weather", con, if_exists="replace", index=False)
    con.close()


def main():
    end = date.today() - timedelta(days=7)  # the archive lags a few days
    start = end - timedelta(days=364)
    frames = []
    for city in CITIES:
        print(f"Fetching {city}...")
        frames.append(transform(city, extract(city, start, end)))
    df = pd.concat(frames, ignore_index=True)
    load(df)
    print(f"Saved {len(df)} rows to {DB_PATH}")


if __name__ == "__main__":
    main()
