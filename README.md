# IPL 2026 Performance Analysis

A SQL project analysing ball-by-ball data from all 74 matches of the 2026 Indian Premier League, using MySQL.

**Status:** in progress

## Tools

- MySQL 8 and MySQL Workbench
- Python (data conversion and loading)
- Git, GitHub and VS Code

## Data

Ball-by-ball JSON data from [Cricsheet](https://cricsheet.org), filtered to the Indian Premier League.
The raw and converted data files are not included in this repository.

| Table | One row per | Rows |
|---|---|---|
| `matches` | match | 74 |
| `deliveries` | ball bowled | 17,527 |

`deliveries.match_id` references `matches.match_id`.

## Project structure

```
schema/     database and table definitions
load/       Python scripts to convert and load the data
analysis/   one SQL file per question
data/       local data files (ignored by Git)
```

## How to run

1. Download the 2026 men's matches in JSON format from Cricsheet and extract them into `data/json/`.
2. Run `schema/01_database.sql`, then `schema/02_tables.sql` in MySQL Workbench.
3. From the project's main folder, run:

```
python -m pip install mysql-connector-python
python load/json_to_csv.py
python load/load_to_mysql.py
```

4. Run the queries in `analysis/`.

The loader connects to `localhost` as `root` and asks for your password.

## Questions

- [ ] Which players won the most player of the match awards?
- [ ] Who are the top run scorers, and what are their strike rates?
- [ ] Which teams scored the most runs, in total and per match?
- [ ] Which are the best batting and bowling teams?
- [ ] Which team performed poorly?
- [ ] Which batters scored the least, given a minimum number of balls?

## Key findings

_To be added as the analysis is completed._

## Notes

- Super overs are excluded from batting and team statistics.
- Wides are not counted as balls faced.
