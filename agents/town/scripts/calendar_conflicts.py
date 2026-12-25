#!/usr/bin/env python3
"""Find overlapping events in a CSV calendar export.

Original MIT-licensed helper for the Town reference. Standard library only,
no network, no credentials. It plans/measures locally; it does not call Town.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta


def main():
    p=argparse.ArgumentParser(description="CSV: title,start,end (ISO datetimes)")
    p.add_argument("csv_file"); a=p.parse_args()
    with open(a.csv_file,newline="",encoding="utf-8") as f: rows=list(csv.DictReader(f))
    ev=sorted((datetime.fromisoformat(r["start"]),datetime.fromisoformat(r["end"]),r["title"]) for r in rows)
    found=0
    for (s1,e1,t1),(s2,e2,t2) in zip(ev,ev[1:]):
        if s2<e1: print(f"CONFLICT: {t1} overlaps {t2}"); found+=1
    print(f"{len(ev)} events, {found} overlaps; propose moves for approval, never auto-move")


if __name__ == "__main__":
    main()
