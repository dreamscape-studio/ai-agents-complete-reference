#!/usr/bin/env python3
"""Total an expense CSV by category and flag duplicates.

Original MIT-licensed helper for the Town reference. Standard library only,
no network, no credentials. It plans/measures locally; it does not call Town.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta


def main():
    p=argparse.ArgumentParser(description="CSV: date,vendor,amount,category")
    p.add_argument("csv_file"); a=p.parse_args()
    totals=defaultdict(float); seen=Counter()
    with open(a.csv_file,newline="",encoding="utf-8") as f:
        for r in csv.DictReader(f):
            totals[r["category"]]+=float(r["amount"]); seen[(r["date"],r["vendor"],r["amount"])]+=1
    for k,v in sorted(totals.items()): print(f"{k:20} {v:.2f}")
    for k,v in seen.items():
        if v>1: print("possible duplicate:",k)


if __name__ == "__main__":
    main()
