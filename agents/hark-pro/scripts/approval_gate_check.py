#!/usr/bin/env python3
"""Check a proposed Hark action against your standing approval rules.

Stdlib-only local helper for Hark Pro users. No network, no credentials,
no destructive actions. Original MIT-licensed content for this reference.
"""

import argparse,sys
def main():
    p=argparse.ArgumentParser(description="Decide act-alone / ask-first / never for a proposed action")
    p.add_argument("--action",required=True,choices=["read","draft","spend","send","book","cancel","credential"])
    p.add_argument("--amount",type=float,default=0)
    p.add_argument("--ceiling",type=float,default=0,help="monthly ceiling incl. plan+purchases")
    p.add_argument("--spent",type=float,default=0,help="already spent this month")
    p.add_argument("--first-time-merchant",action="store_true")
    a=p.parse_args()
    if a.action=="credential": print("NEVER: credential changes are not delegated"); return 2
    if a.action in ("read","draft"): print("ACT ALONE: no approval needed"); return 0
    reasons=[]
    if a.action in ("spend","send","book","cancel"): reasons.append(a.action+" always asks first")
    if a.first_time_merchant: reasons.append("first-time merchant")
    if a.ceiling and a.spent+a.amount>a.ceiling: reasons.append(f"would exceed ceiling {a.ceiling:.2f}")
    print("ASK FIRST: "+"; ".join(reasons)); return 1
if __name__=="__main__": sys.exit(main())
