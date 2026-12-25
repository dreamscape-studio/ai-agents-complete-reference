#!/usr/bin/env python3
"""Split a monthly ceiling by percentages that must sum to 100.
Example: budget_split.py 100 plan=30 credits=20 purchases=50"""
import argparse, sys
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("total",type=float); p.add_argument("parts",nargs="+",
        help="name=percent entries")
    a=p.parse_args(); parsed=[]
    for item in a.parts:
        name,pct=item.split("=",1); parsed.append((name,float(pct)))
    s=sum(v for _,v in parsed)
    if abs(s-100)>0.001:
        print(f"percentages sum to {s}, not 100"); return 1
    for name,pct in parsed: print(f"{name}: {a.total*pct/100:.2f} ({pct:g}%)")
    return 0
if __name__=="__main__": sys.exit(main())
