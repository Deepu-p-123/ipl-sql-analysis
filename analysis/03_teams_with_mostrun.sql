-- Q3: Which teams scored the most runs, in total and per match?
SELECT
    batting_team,
    COUNT(DISTINCT match_id) AS matches_batted,
    SUM(total_runs) AS total_runs,
    ROUND(SUM(total_runs) / COUNT(DISTINCT match_id), 2) AS avg_runs_per_match
FROM deliveries
WHERE is_super_over = 0
GROUP BY batting_team
ORDER BY avg_runs_per_match DESC;