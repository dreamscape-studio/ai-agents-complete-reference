#!/usr/bin/env python3
"""Summarise a draft-approval log CSV: edit rate by outcome.

Original MIT-licensed helper for the Town reference. Standard library only,
no network, no credentials. It plans/measures locally; it does not call Town.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta


def main():
    p=argparse.ArgumentParser(description="CSV with outcome column: approved/edited/rejected")
    p.add_argument("csv_file"); a=p.parse_args()
    with open(a.csv_file,newline="",encoding="utf-8") as f: c=Counter(r["outcome"] for r in csv.DictReader(f))
    total=sum(c.values()) or 1
    for k,v in c.most_common(): print(f"{k:10} {v} ({v/total*100:.1f}%)")
    print("high edit rate = fix style guide/contact tiers before widening send permission")


if __name__ == "__main__":
    main()
