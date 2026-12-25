#!/usr/bin/env python3
"""List overdue follow-ups from a CSV tracker.

Original MIT-licensed helper for the Town reference. Standard library only,
no network, no credentials. It plans/measures locally; it does not call Town.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta


def main():
    p=argparse.ArgumentParser(description="CSV: matter,person,due (YYYY-MM-DD),status")
    p.add_argument("csv_file"); p.add_argument("--today",default=date.today().isoformat()); a=p.parse_args()
    today=date.fromisoformat(a.today)
    with open(a.csv_file,newline="",encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r.get("status","open")=="done": continue
            due=date.fromisoformat(r["due"]); delta=(today-due).days
            state=f"OVERDUE {delta}d" if delta>0 else "due today" if delta==0 else f"in {-delta}d"
            print(f"{state:12} {r['matter']} -> {r['person']} (chase once, then escalate)")


if __name__ == "__main__":
    main()
