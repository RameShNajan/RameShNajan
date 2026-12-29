"""Run with python check.py. Uses only the Python standard library."""
import csv
import sqlite3
from pathlib import Path

with sqlite3.connect(":memory:") as db:
    db.execute("""CREATE TABLE monthly (
        month TEXT PRIMARY KEY, orders INTEGER CHECK (orders > 0),
        revenue_usd INTEGER CHECK (revenue_usd >= 0))""")
    with open("monthly.csv", encoding="utf8") as source:
        rows = csv.reader(source)
        next(rows)
        db.executemany("INSERT INTO monthly VALUES (?, ?, ?)", rows)
    result = db.execute(Path("analysis.sql").read_text(encoding="utf8"))
    print(*(field[0] for field in result.description), sep=" | ")
    data = result.fetchall()
    assert [r[0] for r in data] == [f"2025-{m:02}" for m in range(1,13)]
    for row in data:
        print(*row, sep=" | ")
    assert data[-1][1:] == (1500, 94500, 63, -5.1, 3.1, 8.6), "Review README figures"
