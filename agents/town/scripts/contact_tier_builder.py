#!/usr/bin/env python3
"""Tier contacts by message frequency from a CSV.

Original MIT-licensed helper for the Town reference. Standard library only,
no network, no credentials. It plans/measures locally; it does not call Town.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta


def main():
    p=argparse.ArgumentParser(description="CSV: contact,messages_90d")
    p.add_argument("csv_file"); a=p.parse_args()
    with open(a.csv_file,newline="",encoding="utf-8") as f: rows=list(csv.DictReader(f))
    for r in sorted(rows,key=lambda r:-int(r["messages_90d"])):
        n=int(r["messages_90d"]); tier=1 if n>=30 else 2 if n>=10 else 3
        print(f"Tier {tier}  {r['contact']} ({n} msgs/90d) - confirm manually; frequency is not importance")


if __name__ == "__main__":
    main()
