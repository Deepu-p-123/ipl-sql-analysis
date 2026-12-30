"""Load matches.csv and deliveries.csv into the ipl_analysis database.

Run from the repo root:  python load/load_to_mysql.py
"""
import csv
from getpass import getpass
from pathlib import Path

import mysql.connector

CSV_DIR = Path("data/csv")
TABLES = ["matches", "deliveries"]  # parent table first


def read_csv(table):
    with open(CSV_DIR / f"{table}.csv", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        columns = next(reader)
        # Empty strings become NULL
        rows = [[value or None for value in row] for row in reader]
    return columns, rows


def main():
    connection = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password="Deepu@2002",
        database="ipl_analysis",
    )
    cursor = connection.cursor()

    try:
        # Empty the tables so the script is safe to rerun (child table first)
        for table in reversed(TABLES):
            cursor.execute(f"DELETE FROM {table}")

        for table in TABLES:
            columns, rows = read_csv(table)
            placeholders = ", ".join(["%s"] * len(columns))
            sql = f"INSERT INTO {table} ({', '.join(columns)}) VALUES ({placeholders})"
            cursor.executemany(sql, rows)
            print(f"{table}: inserted {len(rows)} rows")

        connection.commit()
        print("Done")
    except Exception:
        connection.rollback()
        raise
    finally:
        cursor.close()
        connection.close()


if __name__ == "__main__":
    main()