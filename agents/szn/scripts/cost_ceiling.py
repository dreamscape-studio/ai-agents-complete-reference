#!/usr/bin/env python3
"""Check spending against a ceiling. CSV columns: date,category,amount.
Pricing for szn is NOT VERIFIED; your ceiling is the control."""
import argparse, csv, sys
from collections import defaultdict
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file"); p.add_argument("--ceiling",type=float,required=True)
    a=p.parse_args(); by=defaultdict(float); total=0.0
    with open(a.csv_file,newline="",encoding="utf-8") as f:
        for row in csv.DictReader(f):
            amt=float(row["amount"]); total+=amt; by[row["category"].strip()]+=amt
    for k,v in sorted(by.items()): print(f"{k}: {v:.2f}")
    print(f"total: {total:.2f}\nceiling: {a.ceiling:.2f}\nremaining: {a.ceiling-total:.2f}")
    return 1 if total>a.ceiling else 0
if __name__=="__main__": sys.exit(main())
