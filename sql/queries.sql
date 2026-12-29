-- name: city_summary
SELECT city,
       ROUND(AVG(temp_max), 1) AS avg_max_c,
       ROUND(AVG(temp_min), 1) AS avg_min_c,
       ROUND(SUM(rain_mm), 0)  AS total_rain_mm,
       SUM(CASE WHEN rain_mm >= 2.5 THEN 1 ELSE 0 END) AS rainy_days
FROM weather
GROUP BY city
ORDER BY total_rain_mm DESC;

-- name: monthly_trend
SELECT city,
       substr(day, 1, 7) AS month,
       ROUND(AVG(temp_max), 1) AS avg_max_c,
       ROUND(SUM(rain_mm), 1)  AS rain_mm
FROM weather
GROUP BY city, month
ORDER BY city, month;

-- name: hottest_days
WITH ranked AS (
    SELECT city, day, temp_max,
           ROW_NUMBER() OVER (PARTITION BY city ORDER BY temp_max DESC, day) AS rn
    FROM weather
)
SELECT city, day, temp_max
FROM ranked
WHERE rn <= 3
ORDER BY city, rn;

-- name: rolling_7_day
SELECT city, day, temp_max,
       ROUND(AVG(temp_max) OVER (
           PARTITION BY city ORDER BY day
           ROWS BETWEEN 6 PRECEDING AND CURRENT ROW), 2) AS rolling_avg_c
FROM weather
ORDER BY city, day;
