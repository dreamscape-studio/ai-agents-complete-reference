#!/usr/bin/env python3
"""Find overlapping events and too-small gaps in a CSV (title,start,end ISO)."""
import argparse, csv
from datetime import datetime

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", help="CSV with title,start,end (ISO datetimes)")
    p.add_argument("--min-gap-minutes", type=int, default=15)
    a = p.parse_args()
    events = []
    with open(a.file, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            events.append((datetime.fromisoformat(row["start"]),
                           datetime.fromisoformat(row["end"]), row["title"]))
    events.sort()
    problems = 0
    for (s1, e1, t1), (s2, e2, t2) in zip(events, events[1:]):
        gap = (s2 - e1).total_seconds() / 60
        if gap < 0:
            print(f"OVERLAP: {t1} / {t2} by {-gap:.0f} min"); problems += 1
        elif gap < a.min_gap_minutes:
            print(f"TIGHT GAP: {t1} -> {t2} only {gap:.0f} min"); problems += 1
    if not problems: print("no conflicts")

if __name__ == "__main__": main()
