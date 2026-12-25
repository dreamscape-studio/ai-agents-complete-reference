#!/usr/bin/env python3
"""Report overdue waiting-on ledger entries from CSV.

Original utility for the Martin reference (MIT). Local files only; no network,
no credentials, no sending. It supports the human side of delegating inbox,
calendar, follow-up and briefing work to Martin; it does not talk to Martin.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, time, timedelta


def main():
    p = argparse.ArgumentParser(description="List overdue follow-ups from a ledger CSV (person,matter,promised,next_chase).")
    p.add_argument("csv_file", nargs="?"); p.add_argument("--demo", action="store_true")
    p.add_argument("--today", help="override today as YYYY-MM-DD")
    a = p.parse_args(); today = date.fromisoformat(a.today) if a.today else date.today()
    rows = ([{"person":"Alex","matter":"Quote approval","promised":"2026-12-20","next_chase":"2026-12-22"},
             {"person":"Sam","matter":"Signed form","promised":"2026-12-28","next_chase":"2026-12-29"}]
            if a.demo else list(csv.DictReader(open(a.csv_file, newline="", encoding="utf-8"))) if a.csv_file else p.error("give a CSV file or --demo"))
    due = []
    for r in rows:
        promised = date.fromisoformat(r["promised"]); chase = date.fromisoformat(r["next_chase"])
        if chase <= today:
            due.append(((today - promised).days, r))
    for overdue, r in sorted(due, reverse=True):
        print(f"CHASE {r['person']}: {r['matter']} promised {r['promised']} ({overdue} days overdue)")
    print(f"{len(due)} chase(s) due of {len(rows)} ledger entries")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
