"""Convert Cricsheet IPL JSON files into matches.csv and deliveries.csv.

Run from the repo root:  python load/json_to_csv.py
"""
import csv
import json
from pathlib import Path

INPUT_DIR = Path(r"C:\Users\pdeep\Downloads\2026_male_json")
OUTPUT_DIR = Path("data/csv")

MATCH_COLUMNS = [
    "match_id", "season", "match_date", "venue", "city", "stage",
    "team1", "team2", "toss_winner", "toss_decision",
    "winner", "result", "super_over_winner",
    "win_by_runs", "win_by_wickets", "player_of_match",
]

DELIVERY_COLUMNS = [
    "match_id", "innings", "is_super_over", "batting_team",
    "over_no", "ball_seq", "batter", "bowler", "non_striker",
    "batter_runs", "extra_runs", "total_runs", "extra_type",
    "player_out", "wicket_type",
]


def match_row(match_id, info):
    outcome = info["outcome"]
    margin = outcome.get("by", {})
    team1, team2 = info["teams"]
    return {
        "match_id": match_id,
        "season": info["season"],
        "match_date": info["dates"][0],
        "venue": info["venue"],
        "city": info.get("city"),
        "stage": info["event"].get("stage", "League"),
        "team1": team1,
        "team2": team2,
        "toss_winner": info["toss"]["winner"],
        "toss_decision": info["toss"]["decision"],
        "winner": outcome.get("winner"),
        "result": outcome.get("result", "win"),
        "super_over_winner": outcome.get("eliminator"),
        "win_by_runs": margin.get("runs"),
        "win_by_wickets": margin.get("wickets"),
        "player_of_match": "; ".join(info.get("player_of_match", [])),
    }


def delivery_rows(match_id, innings_list):
    for innings_no, innings in enumerate(innings_list, start=1):
        for over in innings.get("overs", []):
            for ball_seq, ball in enumerate(over["deliveries"], start=1):
                wickets = ball.get("wickets", [])
                if len(wickets) > 1:
                    print(f"Warning: two wickets on one ball in match {match_id}")
                wicket = wickets[0] if wickets else {}
                yield {
                    "match_id": match_id,
                    "innings": innings_no,
                    "is_super_over": int(innings.get("super_over", False)),
                    "batting_team": innings["team"],
                    "over_no": over["over"] + 1,
                    "ball_seq": ball_seq,
                    "batter": ball["batter"],
                    "bowler": ball["bowler"],
                    "non_striker": ball["non_striker"],
                    "batter_runs": ball["runs"]["batter"],
                    "extra_runs": ball["runs"]["extras"],
                    "total_runs": ball["runs"]["total"],
                    "extra_type": "; ".join(ball.get("extras", {})),
                    "player_out": wicket.get("player_out"),
                    "wicket_type": wicket.get("kind"),
                }


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    match_count = ball_count = 0

    with open(OUTPUT_DIR / "matches.csv", "w", newline="", encoding="utf-8") as mf, \
         open(OUTPUT_DIR / "deliveries.csv", "w", newline="", encoding="utf-8") as df:
        matches = csv.DictWriter(mf, fieldnames=MATCH_COLUMNS)
        deliveries = csv.DictWriter(df, fieldnames=DELIVERY_COLUMNS)
        matches.writeheader()
        deliveries.writeheader()

        for path in sorted(INPUT_DIR.glob("*.json")):
            with open(path, encoding="utf-8") as f:
                match = json.load(f)
            info = match["info"]
            if info.get("event", {}).get("name") != "Indian Premier League":
                continue

            matches.writerow(match_row(path.stem, info))
            match_count += 1
            for row in delivery_rows(path.stem, match.get("innings", [])):
                deliveries.writerow(row)
                ball_count += 1

    print(f"Wrote {match_count} matches and {ball_count} deliveries to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()