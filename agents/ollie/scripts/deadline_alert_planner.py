#!/usr/bin/env python3
"""Plan two-stage alerts for family deadlines.

CSV columns: title,due,owner,prepare_days. Emits a prepare alert and a
last-safe-moment alert (due minus 1 day, or same morning if prepare is
0) per deadline. Rebuilds deadline warnings once sent by text before
Ollie closed on 2026-11-06. Stdlib only.
"""
import argparse, csv
from datetime import date, timedelta

EXAMPLE = [
    {"title": "Permission form", "due": "2027-01-08", "owner": "Parent A", "prepare_days": "3"},
    {"title": "Card payment", "due": "2027-01-10", "owner": "Parent B", "prepare_days": "2"},
    {"title": "Library books", "due": "2027-01-06", "owner": "Parent A", "prepare_days": "1"},
]

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file", nargs="?", help="deadlines CSV (default: illustrative example)")
    a = p.parse_args(argv)
    rows = list(csv.DictReader(open(a.csv_file, encoding="utf-8"))) if a.csv_file else EXAMPLE
    alerts = []
    for r in rows:
        due = date.fromisoformat(r["due"]); prep = int(r.get("prepare_days") or 2)
        alerts.append((due - timedelta(days=prep), "PREPARE", r))
        alerts.append((due - timedelta(days=1), "LAST SAFE", r))
    for when, kind, r in sorted(alerts, key=lambda x: (x[0], x[1], x[2].get("title", ""))):
        print(f"{when}  {kind:9} {r['title']} (due {r['due']}, owner {r.get('owner','UNASSIGNED')})")
    print("\nName the actor in every alert; an unowned deadline is a missed deadline.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
