#!/usr/bin/env python3
"""Compute warning dates before deadlines.

Original MIT-licensed helper for the Town reference. Standard library only,
no network, no credentials. It plans/measures locally; it does not call Town.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta


def main():
    p=argparse.ArgumentParser(description="CSV: matter,due ; warns at 7/2/0 days")
    p.add_argument("csv_file"); a=p.parse_args()
    with open(a.csv_file,newline="",encoding="utf-8") as f:
        for r in csv.DictReader(f):
            due=date.fromisoformat(r["due"])
            print(r["matter"], "warn:", ", ".join(str(due-timedelta(days=d)) for d in (7,2,0)))


if __name__ == "__main__":
    main()
