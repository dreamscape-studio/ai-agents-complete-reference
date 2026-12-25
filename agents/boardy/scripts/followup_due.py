#!/usr/bin/env python3
"""List tracker rows whose follow-up date is due.

Unofficial helper for the Boardy reference. Local only: no network,
no credentials, no destructive actions. Checked 2026-12-25.
"""
import argparse, csv, json, os, re
from collections import Counter
from datetime import date

def main():
    p=argparse.ArgumentParser(description="List tracker rows whose follow-up date is due.")
    p.add_argument("csv_file");p.add_argument("--today",default=date.today().isoformat());a=p.parse_args()
    today=date.fromisoformat(a.today)
    for r in csv.DictReader(open(a.csv_file,encoding="utf-8")):
        d=(r.get("follow_up") or "").strip()
        if d and date.fromisoformat(d)<=today and (r.get("status") or "").lower() not in ("closed","declined"):
            print(d,r.get("name",""),r.get("status",""))

if __name__=="__main__":
    main()
