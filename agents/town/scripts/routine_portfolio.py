#!/usr/bin/env python3
"""Rank routines by minutes saved per credit to fit Starter/Pro limits.

Original MIT-licensed helper for the Town reference. Standard library only,
no network, no credentials. It plans/measures locally; it does not call Town.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta


def main():
    p=argparse.ArgumentParser(description="CSV: name,minutes_saved_month,credits_month")
    p.add_argument("csv_file"); p.add_argument("--keep",type=int,default=2,help="routines to keep (Starter=2)"); a=p.parse_args()
    with open(a.csv_file,newline="",encoding="utf-8") as f: rows=list(csv.DictReader(f))
    for r in rows: r["value"]=float(r["minutes_saved_month"])/max(1.0,float(r["credits_month"]))
    rows.sort(key=lambda r:-r["value"])
    for i,r in enumerate(rows): print(f"{'KEEP' if i<a.keep else 'cut ':4} {r['name']}: {r['value']:.2f} min/credit")


if __name__ == "__main__":
    main()
