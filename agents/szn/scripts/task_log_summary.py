#!/usr/bin/env python3
"""Summarise a szn task log CSV. Local only.
Columns: date,task,cost,verdict (cost numeric, may be blank)."""
import argparse, csv, sys
from collections import Counter
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file"); a=p.parse_args()
    verdicts=Counter(); total=0.0; rows=0; bad=[]
    with open(a.csv_file,newline="",encoding="utf-8") as f:
        for n,row in enumerate(csv.DictReader(f),2):
            rows+=1; verdicts[(row.get("verdict") or "blank").strip() or "blank"]+=1
            c=(row.get("cost") or "").strip()
            if c:
                try: total+=float(c.replace(",",""))
                except ValueError: bad.append(n)
    print(f"tasks: {rows}\ntotal cost: {total:.2f}")
    for k,v in sorted(verdicts.items()): print(f"verdict {k}: {v}")
    if bad: print("non-numeric cost on lines:",bad); return 1
    return 0
if __name__=="__main__": sys.exit(main())
