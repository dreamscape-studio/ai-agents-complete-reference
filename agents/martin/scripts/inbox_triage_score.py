#!/usr/bin/env python3
"""Score inbox items into triage buckets from a CSV export.

Original utility for the Martin reference (MIT). Local files only; no network,
no credentials, no sending. It supports the human side of delegating inbox,
calendar, follow-up and briefing work to Martin; it does not talk to Martin.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, time, timedelta


def bucket(score):
    return "decide-today" if score >= 70 else "draft-ready" if score >= 40 else "waiting" if score >= 15 else "file-or-ignore"
def main():
    p = argparse.ArgumentParser(description="Score CSV inbox items (sender,subject,days_waiting,deadline_days,needs_decision) into Martin triage buckets.")
    p.add_argument("csv_file", nargs="?", help="CSV with sender,subject,days_waiting,deadline_days,needs_decision")
    p.add_argument("--demo", action="store_true", help="run on built-in sample rows")
    a = p.parse_args()
    rows = ([{"sender":"client@example.com","subject":"Contract sign-off","days_waiting":"3","deadline_days":"1","needs_decision":"yes"},
             {"sender":"news@example.com","subject":"Weekly digest","days_waiting":"1","deadline_days":"30","needs_decision":"no"}]
            if a.demo else list(csv.DictReader(open(a.csv_file, newline="", encoding="utf-8"))) if a.csv_file else p.error("give a CSV file or --demo"))
    for r in rows:
        score = min(int(r.get("days_waiting") or 0) * 10, 40)
        d = int(r.get("deadline_days") or 99)
        score += 40 if d <= 1 else 25 if d <= 3 else 10 if d <= 7 else 0
        score += 30 if str(r.get("needs_decision","")).lower() in ("yes","true","1") else 0
        print(f"{bucket(score):14} {score:3}  {r.get('sender','?')}  {r.get('subject','')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
