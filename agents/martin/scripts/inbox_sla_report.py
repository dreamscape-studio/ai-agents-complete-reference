#!/usr/bin/env python3
"""Reply-time statistics from an inbox CSV.

Original utility for the Martin reference (MIT). Local files only; no network,
no credentials, no sending. It supports the human side of delegating inbox,
calendar, follow-up and briefing work to Martin; it does not talk to Martin.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, time, timedelta


def main():
    p = argparse.ArgumentParser(description="Reply SLA stats from CSV (sender,received,replied) with ISO dates; blank replied = open.")
    p.add_argument("csv_file", nargs="?"); p.add_argument("--demo", action="store_true")
    p.add_argument("--today", help="YYYY-MM-DD")
    a = p.parse_args(); today = date.fromisoformat(a.today) if a.today else date.today()
    rows = ([{"sender":"Alex","received":"2026-12-20","replied":"2026-12-21"},
             {"sender":"Sam","received":"2026-12-18","replied":""}]
            if a.demo else list(csv.DictReader(open(a.csv_file, newline="", encoding="utf-8"))) if a.csv_file else p.error("give a CSV file or --demo"))
    waits, open_rows = [], []
    for r in rows:
        received = date.fromisoformat(r["received"])
        if r.get("replied"): waits.append((date.fromisoformat(r["replied"]) - received).days)
        else: open_rows.append(((today - received).days, r["sender"]))
    if waits: print(f"replied {len(waits)}: average {sum(waits)/len(waits):.1f} days, worst {max(waits)} days")
    for age, sender in sorted(open_rows, reverse=True): print(f"OPEN {sender}: waiting {age} days")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
