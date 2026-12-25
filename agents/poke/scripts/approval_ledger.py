#!/usr/bin/env python3
"""Summarise an approvals CSV (columns: date,decision,status,amount)."""
import argparse, csv
from collections import defaultdict

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", help="CSV with date,decision,status,amount")
    a = p.parse_args()
    totals, counts = defaultdict(float), defaultdict(int)
    with open(a.file, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            status = (row.get("status") or "?").strip().lower()
            counts[status] += 1
            try: totals[status] += float(row.get("amount") or 0)
            except ValueError: pass
    for status in sorted(counts):
        print(f"{status}: {counts[status]} decisions, total {totals[status]:.2f}")

if __name__ == "__main__": main()
