#!/usr/bin/env python3
"""Validate an approval log CSV for missing gates.

Original utility for the Martin reference (MIT). Local files only; no network,
no credentials, no sending. It supports the human side of delegating inbox,
calendar, follow-up and briefing work to Martin; it does not talk to Martin.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, time, timedelta


REQUIRED = ["item", "type", "to_whom", "approved", "evidence"]
def main():
    p = argparse.ArgumentParser(description="Check approval log CSV for rows missing approval or evidence.")
    p.add_argument("csv_file", nargs="?"); p.add_argument("--demo", action="store_true")
    a = p.parse_args()
    rows = ([{"item":"Reply to Alex","type":"send","to_whom":"Alex","approved":"yes","evidence":"thread link"},
             {"item":"Text Sam","type":"send","to_whom":"Sam","approved":"","evidence":""}]
            if a.demo else list(csv.DictReader(open(a.csv_file, newline="", encoding="utf-8"))) if a.csv_file else p.error("give a CSV file or --demo"))
    bad = 0
    for i, r in enumerate(rows, 1):
        missing = [f for f in REQUIRED if not str(r.get(f,"")).strip()]
        if missing:
            print(f"row {i} {r.get('item','?')}: missing {', '.join(missing)}"); bad += 1
    print(f"{bad} incomplete row(s) of {len(rows)}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
