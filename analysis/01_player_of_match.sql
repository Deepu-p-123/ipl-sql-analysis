-- Q1: Which players won the most player of the match awards?
SELECT
    player_of_match,
    COUNT(*) AS awards,
    DENSE_RANK() OVER (ORDER BY COUNT(*) DESC) AS award_rank
FROM matches
WHERE player_of_match IS NOT NULL
GROUP BY player_of_match
ORDER BY awards DESC, player_of_match;

-- Finding: In IPL 2026, four players shared the most player of the match
-- awards, with 3 each: Ishan Kishan, SV Samson, V Kohli and V Suryavanshi.