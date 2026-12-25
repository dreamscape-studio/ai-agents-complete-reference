#!/usr/bin/env python3
"""Summarise a memory-correction CSV (date,item,action) with deletion count.

Original utility for the rabbit OS3 reference (MIT). Safe, offline,
standard library only; read-only unless an output path is given.
"""

import argparse, csv, sys
from collections import Counter
def main():
    p=argparse.ArgumentParser(description="Summarise memory corrections"); p.add_argument("csv_file"); a=p.parse_args()
    rows=list(csv.DictReader(open(a.csv_file,encoding="utf-8"))); c=Counter(r["action"].strip().lower() for r in rows)
    print(f"{len(rows)} corrections:",dict(c))
    print("deletions confirmed in log:",c.get("deleted",0))
    return 0
if __name__=="__main__": sys.exit(main())
