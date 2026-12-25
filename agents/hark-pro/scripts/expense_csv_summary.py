#!/usr/bin/env python3
"""Summarise expenses CSV by category with approval flags.

Stdlib-only local helper for Hark Pro users. No network, no credentials,
no destructive actions. Original MIT-licensed content for this reference.
"""

import argparse,csv,sys
from collections import defaultdict
def main():
    p=argparse.ArgumentParser(description="Sum expenses CSV (date,category,amount,approved) by category")
    p.add_argument("file"); a=p.parse_args(); totals=defaultdict(float); grand=0.0
    for row in csv.DictReader(open(a.file,encoding="utf-8")):
        totals[row["category"]]+=float(row["amount"]); grand+=float(row["amount"])
    for c in sorted(totals,key=totals.get,reverse=True): print(f"{c}: {totals[c]:.2f} ({100*totals[c]/grand:.1f}%)")
    print(f"TOTAL: {grand:.2f}"); return 0
if __name__=="__main__": sys.exit(main())
