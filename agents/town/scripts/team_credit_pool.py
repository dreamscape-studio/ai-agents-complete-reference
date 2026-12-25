#!/usr/bin/env python3
"""Check pooled Team credit use per person against soft caps.

Original MIT-licensed helper for the Town reference. Standard library only,
no network, no credentials. It plans/measures locally; it does not call Town.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta


def main():
    p=argparse.ArgumentParser(description="CSV: person,credits_used ; pool total via --pool")
    p.add_argument("csv_file"); p.add_argument("--pool",type=float,required=True); a=p.parse_args()
    with open(a.csv_file,newline="",encoding="utf-8") as f: rows=list(csv.DictReader(f))
    total=sum(float(r["credits_used"]) for r in rows); soft=a.pool/max(1,len(rows))
    for r in rows:
        u=float(r["credits_used"]); print(f"{r['person']:20} {u:.0f} {'OVER soft cap' if u>soft else ''}")
    print(f"pool used {total:.0f}/{a.pool:.0f} ({total/a.pool*100:.1f}%)")


if __name__ == "__main__":
    main()
