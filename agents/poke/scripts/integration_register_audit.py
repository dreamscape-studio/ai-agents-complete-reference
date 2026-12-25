#!/usr/bin/env python3
"""Flag stale connections in a register CSV (service,scope,last_checked)."""
import argparse, csv
from datetime import date

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", help="CSV with service,scope,last_checked")
    p.add_argument("--stale-days", type=int, default=90)
    p.add_argument("--today", help="YYYY-MM-DD (default today)")
    a = p.parse_args()
    today = date.fromisoformat(a.today) if a.today else date.today()
    with open(a.file, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            age = (today - date.fromisoformat(row["last_checked"])).days
            flag = "STALE - review or revoke" if age > a.stale_days else "ok"
            print(f"{row['service']}: scope={row.get('scope','?')} checked {age}d ago [{flag}]")

if __name__ == "__main__": main()
