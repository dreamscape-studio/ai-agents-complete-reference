#!/usr/bin/env python3
"""Build a sorted incident timeline from a CSV of timestamp,event rows.

Timestamps in ISO format. Prints events in order with gaps between them,
which often shows where detection lagged behind the incident. Read-only.
"""
import argparse, csv, datetime, sys

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("csvfile", help="CSV with timestamp,event columns (ISO timestamps)")
    args = ap.parse_args()
    rows = []
    with open(args.csvfile, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            when = datetime.datetime.fromisoformat(row["timestamp"].strip())
            rows.append((when, row["event"].strip()))
    rows.sort()
    previous = None
    for when, event in rows:
        gap = ""
        if previous is not None:
            gap = f"  (+{when - previous})"
        print(f"{when.isoformat()}  {event}{gap}")
        previous = when
    if rows:
        print(f"Span: {rows[-1][0] - rows[0][0]} across {len(rows)} event(s).")
    return 0

if __name__ == "__main__":
    sys.exit(main())
