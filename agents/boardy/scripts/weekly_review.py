#!/usr/bin/env python3
"""Summarise tracker activity counts for a weekly review.

Unofficial helper for the Boardy reference. Local only: no network,
no credentials, no destructive actions. Checked 2026-12-25.
"""
import argparse, csv, json, os, re
from collections import Counter
from datetime import date

def main():
    p=argparse.ArgumentParser(description="Summarise tracker activity counts for a weekly review.")
    p.add_argument("csv_file");a=p.parse_args();rows=list(csv.DictReader(open(a.csv_file,encoding="utf-8")))
    by=Counter((r.get("type") or "unknown").strip() for r in rows)
    print(f"rows={len(rows)}")
    for k in sorted(by): print(k,by[k])
    print("Reminder: close loops, thank people, report outcomes to Boardy.")

if __name__=="__main__":
    main()
