#!/usr/bin/env python3
"""Score inbox items from CSV into decide/draft/file/ignore for Town triage review.

Original MIT-licensed helper for the Town reference. Standard library only,
no network, no credentials. It plans/measures locally; it does not call Town.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta


def main():
    p=argparse.ArgumentParser(description="Score CSV inbox (sender,subject,age_days,priority 1-3,needs_reply 0/1)")
    p.add_argument("csv_file"); a=p.parse_args()
    with open(a.csv_file,newline="",encoding="utf-8") as f: rows=list(csv.DictReader(f))
    for r in rows:
        score=int(r.get("priority",1))*2+(2 if r.get("needs_reply")=="1" else 0)-(1 if float(r.get("age_days",0))>7 else 0)
        bucket="decide today" if score>=6 else "draft reply" if score>=4 else "file" if score>=2 else "ignore"
        print(f"{bucket:12} {r.get('sender','?')} :: {r.get('subject','')}")
    print(f"{len(rows)} items scored locally; no mail was read or sent")


if __name__ == "__main__":
    main()
