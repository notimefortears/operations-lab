import csv
import sqlite3
import sys
from datetime import date


def ingest(db, rows):
    db.execute("CREATE TABLE IF NOT EXISTS events(id TEXT PRIMARY KEY, day TEXT, units INTEGER)")
    with db:
        for row in rows:
            key = row["id"].strip()
            day = date.fromisoformat(row["day"]).isoformat()
            units = int(row["units"])
            if not key or units < 0:
                raise ValueError("invalid event")
            previous = db.execute("SELECT day, units FROM events WHERE id=?", (key,)).fetchone()
            if previous and previous != (day, units):
                raise ValueError(f"conflicting event {key}")
            if not previous:
                db.execute("INSERT INTO events VALUES(?,?,?)", (key, day, units))
    return db.execute("SELECT day, SUM(units) FROM events GROUP BY day ORDER BY day").fetchall()


if __name__ == "__main__":
    db = sqlite3.connect(sys.argv[2] if len(sys.argv) > 2 else ":memory:")
    with open(sys.argv[1]) as file:
        print(ingest(db, csv.DictReader(file)))
