#!/usr/bin/env python3
"""Summarise a CSV receipt ledger of Hark-approved purchases by month.

Stdlib-only local helper for Hark Pro users. No network, no credentials,
no destructive actions. Original MIT-licensed content for this reference.
"""

import argparse,csv,sys
from collections import defaultdict
def main():
    p=argparse.ArgumentParser(description="Sum receipts CSV (date,merchant,amount,approved) by month")
    p.add_argument("file"); p.add_argument("--ceiling",type=float); a=p.parse_args()
    totals=defaultdict(float); unapproved=[]
    for row in csv.DictReader(open(a.file,encoding="utf-8")):
        totals[row["date"][:7]]+=float(row["amount"])
        if row.get("approved","").strip().lower() not in ("yes","y","true"): unapproved.append(row)
    for m in sorted(totals):
        flag=" OVER CEILING" if a.ceiling and totals[m]>a.ceiling else ""
        print(f"{m}: {totals[m]:.2f}{flag}")
    for r in unapproved: print(f"UNAPPROVED? {r['date']} {r['merchant']} {r['amount']}")
    return 1 if unapproved else 0
if __name__=="__main__": sys.exit(main())
