# City Weather Analytics

An end-to-end data analysis project on the last 12 months of weather in six Indian cities.

**Flow:** Open-Meteo REST API → Python/pandas cleaning → SQLite → SQL analysis → CSV and charts → FastAPI endpoints

## Questions answered
1. Which city received the most rain, and on how many days?
2. How does the daily high change month by month?
3. What were the three hottest days in each city?
4. What is the 7-day rolling temperature trend?

## Skills shown
REST API consumption and design, data cleaning, SQL (aggregation, CTEs, window functions), visualisation, unit testing, GitHub Actions.

## Run it
Needs Python 3.10 or newer.

```bash
python -m venv .venv
# Windows:  .venv\Scripts\activate
# macOS/Linux:  source .venv/bin/activate
pip install -r requirements.txt
python -m src.pipeline      # download and store data
python -m src.analysis      # create reports/
python -m pytest            # run tests
uvicorn src.api:app --reload
```
Then open http://127.0.0.1:8000/docs.

## Key findings
- Kolkata had the most rain (2,185 mm over 155 rainy days); Mumbai had 1,972 mm over only 100.
- Chennai was the warmest, with an average high of 32.9 °C.
- Bengaluru had the lowest average high (29.6 °C) and the least rain (744 mm).

![Rainfall](reports/rainfall_by_city.png)
![Temperature](reports/monthly_temperature.png)

## Limitations
The data is modelled/reanalysis data for one point per city, not a weather station reading. One year is too short to show climate trends.

## Data source
[Open-Meteo](https://open-meteo.com/) (CC BY 4.0, free for non-commercial use).
