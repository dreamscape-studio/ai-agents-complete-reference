#!/usr/bin/env python3
"""Audit a connection inventory CSV (service,connected_on,last_used) for stale links."""
import argparse, csv
from datetime import date
def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file")
    p.add_argument("--stale-days", type=int, default=30)
    p.add_argument("--today", help="YYYY-MM-DD")
    a = p.parse_args()
    today = date.fromisoformat(a.today) if a.today else date.today()
    for row in csv.DictReader(open(a.csv_file, newline="", encoding="utf-8")):
        last = date.fromisoformat(row["last_used"]) if row.get("last_used") else None
        age = (today - last).days if last else None
        flag = "DISCONNECT?" if age is None or age > a.stale_days else "ok"
        print(f"{flag:>11}  {row['service']}  last used {row.get('last_used') or 'never'}")
    print("Disconnecting stops new access; request deletion separately if needed.")
if __name__ == "__main__":
    main()
