"""Run the SQL queries, export CSV reports and draw charts."""
import re
import sqlite3
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from src.pipeline import DB_PATH

SQL_FILE = Path(__file__).resolve().parent.parent / "sql" / "queries.sql"
REPORTS = Path("reports")


def load_queries():
    parts = re.split(r"-- name: (\w+)\n", SQL_FILE.read_text())
    return dict(zip(parts[1::2], parts[2::2]))


def run_query(name, db_path=DB_PATH):
    if not db_path.exists():
        raise FileNotFoundError("Run `python -m src.pipeline` first.")
    con = sqlite3.connect(db_path)
    try:
        return pd.read_sql(load_queries()[name], con)
    finally:
        con.close()


def main():
    REPORTS.mkdir(exist_ok=True)
    results = {name: run_query(name) for name in load_queries()}
    for name, df in results.items():
        df.to_csv(REPORTS / f"{name}.csv", index=False)

    summary = results["city_summary"]
    summary.plot.bar(x="city", y="total_rain_mm", legend=False,
                     title="Total rainfall, last 12 months (mm)")
    plt.tight_layout()
    plt.savefig(REPORTS / "rainfall_by_city.png", dpi=150)
    plt.close()

    trend = results["monthly_trend"].pivot(index="month", columns="city", values="avg_max_c")
    trend.plot(figsize=(10, 5), marker="o", title="Average daily high by month (°C)")
    plt.tight_layout()
    plt.savefig(REPORTS / "monthly_temperature.png", dpi=150)
    plt.close()

    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
