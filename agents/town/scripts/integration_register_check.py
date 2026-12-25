#!/usr/bin/env python3
"""Check an integration register CSV for stale reviews and missing revocation paths.

Original MIT-licensed helper for the Town reference. Standard library only,
no network, no credentials. It plans/measures locally; it does not call Town.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta


def main():
    p=argparse.ArgumentParser(description="CSV: service,scope,revoke,last_checked")
    p.add_argument("csv_file"); p.add_argument("--stale-days",type=int,default=90); a=p.parse_args()
    today=date.today()
    with open(a.csv_file,newline="",encoding="utf-8") as f:
        for r in csv.DictReader(f):
            age=(today-date.fromisoformat(r["last_checked"])).days
            print(r["service"], "STALE" if age>a.stale_days else "ok", "NO REVOKE PATH" if not r.get("revoke") else "")


if __name__ == "__main__":
    main()
