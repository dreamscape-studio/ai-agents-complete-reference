#!/usr/bin/env python3
"""Summarise a weekly Town review CSV of tasks, credits and errors.

Original MIT-licensed helper for the Town reference. Standard library only,
no network, no credentials. It plans/measures locally; it does not call Town.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta


def main():
    p=argparse.ArgumentParser(description="CSV: task,credits,minutes_saved,error 0/1")
    p.add_argument("csv_file"); a=p.parse_args()
    with open(a.csv_file,newline="",encoding="utf-8") as f: rows=list(csv.DictReader(f))
    credits=sum(float(r["credits"]) for r in rows); mins=sum(float(r["minutes_saved"]) for r in rows)
    errors=sum(int(r["error"]) for r in rows)
    print(f"tasks={len(rows)} credits={credits:.0f} minutes_saved={mins:.0f} errors={errors}")
    print(f"minutes per credit: {mins/max(1,credits):.2f}; tighten one rule for each error")


if __name__ == "__main__":
    main()
