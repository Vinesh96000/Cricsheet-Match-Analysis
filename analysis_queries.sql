-- ### BATTING ANALYSIS ###

-- Query 1: Top 10 run-scorers in T20s (including IPL).
SELECT batter, SUM(runs_batter) AS total_runs
FROM t20_deliveries
GROUP BY batter
ORDER BY total_runs DESC
LIMIT 10;

-- Query 2: Top 10 run-scorers in ODIs.
SELECT batter, SUM(runs_batter) AS total_runs
FROM odi_deliveries
GROUP BY batter
ORDER BY total_runs DESC
LIMIT 10;

-- Query 3: Top 10 players by number of sixes in T20s/IPL.
SELECT batter, COUNT(*) as sixes_count
FROM t20_deliveries
WHERE runs_batter = 6
GROUP BY batter
ORDER BY sixes_count DESC
LIMIT 10;

-- Query 4: Top 10 players with the best batting strike rate in T20s (minimum 500 balls faced).
SELECT batter, (SUM(runs_batter) * 100.0 / COUNT(*)) AS strike_rate
FROM t20_deliveries
WHERE wicket_kind != 'obstructing the field' -- Exclude non-delivery balls
GROUP BY batter
HAVING COUNT(*) > 500
ORDER BY strike_rate DESC
LIMIT 10;

-- Query 5: Highest individual scores in a single ODI match.
SELECT m.season, d.batter, SUM(d.runs_batter) AS score
FROM odi_deliveries d
JOIN odi_matches m ON d.match_id = m.match_id
GROUP BY m.season, d.match_id, d.batter
ORDER BY score DESC
LIMIT 10;

-- ### BOWLING ANALYSIS ###

-- Query 6: Top 10 wicket-takers in T20s/IPL.
SELECT bowler, COUNT(*) AS total_wickets
FROM t20_deliveries
WHERE wicket_kind NOT IN ('no wicket', 'run out', 'obstructing the field')
GROUP BY bowler
ORDER BY total_wickets DESC
LIMIT 10;

-- Query 7: Top 10 wicket-takers in Test matches.
SELECT bowler, COUNT(*) AS total_wickets
FROM test_deliveries
WHERE wicket_kind NOT IN ('no wicket', 'run out', 'obstructing the field')
GROUP BY bowler
ORDER BY total_wickets DESC
LIMIT 10;

-- Query 8: Top 10 bowlers with the best economy rate in T20s (minimum 50 overs).
SELECT bowler, SUM(runs_batter + runs_extras) / (COUNT(*) / 6.0) AS economy_rate
FROM t20_deliveries
GROUP BY bowler
HAVING COUNT(*) > (50 * 6)
ORDER BY economy_rate ASC
LIMIT 10;

-- Query 9: Most common types of dismissals in Test cricket.
SELECT wicket_kind, COUNT(*) AS dismissal_count
FROM test_deliveries
WHERE wicket_kind != 'no wicket'
GROUP BY wicket_kind
ORDER BY dismissal_count DESC;

-- Query 10: Best bowling figures in a single T20 match.
SELECT m.season, d.bowler, COUNT(*) AS wickets, SUM(d.runs_batter + d.runs_extras) as runs_conceded
FROM t20_deliveries d
JOIN t20_matches m ON d.match_id = m.match_id
WHERE d.wicket_kind NOT IN ('no wicket', 'run out', 'obstructing the field')
GROUP BY m.season, d.match_id, d.bowler
ORDER BY wickets DESC, runs_conceded ASC
LIMIT 10;

-- ### TEAM & MATCH ANALYSIS ###

-- Query 11: Which team has won the most Test matches?
SELECT outcome_winner, COUNT(*) AS wins
FROM test_matches
WHERE outcome_winner IS NOT NULL AND outcome_winner != 'no result'
GROUP BY outcome_winner
ORDER BY wins DESC
LIMIT 10;

-- Query 12: Which team has won the most ODI matches?
SELECT outcome_winner, COUNT(*) AS wins
FROM odi_matches
WHERE outcome_winner IS NOT NULL AND outcome_winner != 'no result'
GROUP BY outcome_winner
ORDER BY wins DESC
LIMIT 10;

-- Query 13: Which team has won the most T20/IPL matches?
SELECT outcome_winner, COUNT(*) AS wins
FROM t20_matches
WHERE outcome_winner IS NOT NULL AND outcome_winner != 'no result'
GROUP BY outcome_winner
ORDER BY wins DESC
LIMIT 10;

-- Query 14: Top 10 venues that have hosted the most T20/IPL matches.
SELECT venue, COUNT(*) AS matches_hosted
FROM t20_matches
GROUP BY venue
ORDER BY matches_hosted DESC
LIMIT 10;

-- Query 15: Top 10 players with the most "Player of the Match" awards in ODIs.
SELECT player_of_match, COUNT(*) AS awards_count
FROM odi_matches
WHERE player_of_match IS NOT NULL
GROUP BY player_of_match
ORDER BY awards_count DESC
LIMIT 10;

-- Query 16: What is the number of T20/IPL matches played per season?
SELECT season, COUNT(*) AS matches_played
FROM t20_matches
GROUP BY season
ORDER BY season ASC;

-- Query 17: How does winning the toss affect match outcomes in ODIs?
SELECT 'Won Toss and Won Match' AS result_type, COUNT(*) AS count
FROM odi_matches
WHERE toss_winner = outcome_winner
UNION ALL
SELECT 'Won Toss and Lost Match' AS result_type, COUNT(*) AS count
FROM odi_matches
WHERE toss_winner != outcome_winner;

-- Query 18: Which team has won the most tosses in T20s/IPL?
SELECT toss_winner, COUNT(*) as toss_wins
FROM t20_matches
GROUP BY toss_winner
ORDER BY toss_wins DESC
LIMIT 10;
    
-- Query 19: Which ODI match was won by the largest margin of runs?
SELECT season, team1, team2, outcome_winner, margin_runs
FROM odi_matches
ORDER BY margin_runs DESC
LIMIT 1;

-- Query 20: Which T20 match was won by the largest margin of wickets?
SELECT season, team1, team2, outcome_winner, margin_wickets
FROM t20_matches
ORDER BY margin_wickets DESC
LIMIT 1;