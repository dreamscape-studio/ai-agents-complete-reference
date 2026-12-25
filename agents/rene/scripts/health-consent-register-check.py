#!/usr/bin/env python3
"""Validate a health-category consent register CSV: category,purpose,review_date.

Original stdlib-only helper for the unofficial Rene reference (MIT).
General scheduling information only where health-adjacent; not medical advice.
"""

import argparse,csv
from datetime import date
p=argparse.ArgumentParser(description="Check consent register completeness and overdue reviews")
p.add_argument("csvfile"); a=p.parse_args(); today=date.today(); bad=0
allowed={"sleep","steps","workouts","heart rate"}
for r in csv.DictReader(open(a.csvfile,newline="")):
    cat=(r.get("category") or "").strip().lower()
    if cat not in allowed: print(f"UNKNOWN category: {cat!r}"); bad+=1; continue
    if not (r.get("purpose") or "").strip(): print(f"{cat}: missing purpose"); bad+=1
    try:
        if date.fromisoformat(r["review_date"])<today: print(f"{cat}: review overdue ({r['review_date']})"); bad+=1
    except Exception: print(f"{cat}: bad review_date {r.get('review_date')!r}"); bad+=1
print("OK" if bad==0 else f"{bad} issue(s)")
