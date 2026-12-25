#!/usr/bin/env python3
"""Stats from a task CSV (task,status,cost,minutes_saved)."""
import argparse, csv
from collections import Counter

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", help="CSV with task,status,cost,minutes_saved")
    a = p.parse_args()
    counts, cost, saved = Counter(), 0.0, 0.0
    with open(a.file, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            counts[(row.get("status") or "?").strip().lower()] += 1
            cost += float(row.get("cost") or 0)
            saved += float(row.get("minutes_saved") or 0)
    for status, n in sorted(counts.items()): print(f"{status}: {n}")
    print(f"total cost: {cost:.2f}")
    print(f"minutes saved: {saved:.0f} ({saved / 60:.1f} hours)")

if __name__ == "__main__": main()
