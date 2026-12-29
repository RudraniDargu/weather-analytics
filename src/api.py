"""REST API that serves the analysis results."""
from fastapi.responses import RedirectResponse
from fastapi import FastAPI, HTTPException

from src.analysis import run_query
from src.pipeline import CITIES

app = FastAPI(title="City Weather Analytics API")


def query(name):
    try:
        return run_query(name)
    except FileNotFoundError as error:
        raise HTTPException(status_code=503, detail=str(error))


@app.get("/summary")
def summary():
    return query("city_summary").to_dict(orient="records")


@app.get("/cities/{city}/monthly")
def monthly(city: str):
    name = city.title()
    if name not in CITIES:
        raise HTTPException(status_code=404, detail="Unknown city")
    df = query("monthly_trend")
    return df[df["city"] == name].to_dict(orient="records")
@app.get("/", include_in_schema=False)
def home():
    return RedirectResponse("/docs")
