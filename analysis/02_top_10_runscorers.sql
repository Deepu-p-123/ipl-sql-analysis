-- Q2: Who are the top 10 run scorers, and what are their strike rates?
SELECT
    batter,
    SUM(batter_runs) AS runs,
    SUM(CASE WHEN extra_type LIKE '%wides%' THEN 0 ELSE 1 END) AS balls_faced,
    ROUND(
        SUM(batter_runs) * 100.0
        / NULLIF(SUM(CASE WHEN extra_type LIKE '%wides%' THEN 0 ELSE 1 END), 0),
        2
    ) AS strike_rate
FROM deliveries
WHERE is_super_over = 0
GROUP BY batter
ORDER BY runs DESC
LIMIT 10;