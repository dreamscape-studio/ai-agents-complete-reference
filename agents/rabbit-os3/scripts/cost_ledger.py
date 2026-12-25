#!/usr/bin/env python3
"""Sum an OS3 cost ledger CSV (category,amount) against a monthly ceiling.

Original utility for the rabbit OS3 reference (MIT). Safe, offline,
standard library only; read-only unless an output path is given.
"""

import argparse, csv, sys
from collections import defaultdict
def main():
    p=argparse.ArgumentParser(description="Sum OS3 costs against a ceiling"); p.add_argument("csv_file"); p.add_argument("--ceiling",type=float,required=True); a=p.parse_args()
    totals=defaultdict(float)
    for r in csv.DictReader(open(a.csv_file,encoding="utf-8")): totals[r["category"]]+=float(r["amount"])
    total=sum(totals.values())
    for k in sorted(totals): print(f"{k}: {totals[k]:.2f}")
    print(f"total: {total:.2f} of ceiling {a.ceiling:.2f} ({100*total/a.ceiling:.0f}%)")
    return 1 if total>a.ceiling else 0
if __name__=="__main__": sys.exit(main())
