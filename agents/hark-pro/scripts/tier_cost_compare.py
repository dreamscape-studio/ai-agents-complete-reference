#!/usr/bin/env python3
"""Compare Hark tier costs over a horizon using dated published prices.

Stdlib-only local helper for Hark Pro users. No network, no credentials,
no destructive actions. Original MIT-licensed content for this reference.
"""

import argparse,sys
TIERS={"free":0,"pro2":20,"pro3":100}  # USD/month, checked 2026-12-25; quotas unpublished, multiples 1x/2x/10x
def main():
    p=argparse.ArgumentParser(description="Compare free/Pro2/Pro3 cost over N months (prices checked 2026-12-25)")
    p.add_argument("--months",type=int,default=12); p.add_argument("--limit-hits-per-month",type=float,default=0)
    a=p.parse_args()
    for name,price in TIERS.items(): print(f"{name}: ${price}/month, ${price*a.months} over {a.months} months")
    print("Pro4 ($200 footnote): general availability NOT VERIFIED - excluded.")
    if a.limit_hits_per_month==0: print("No limit hits logged: stay free until a bottleneck is named.")
    elif a.limit_hits_per_month<10: print("Occasional limit hits: Pro2 (2x) is the usual first step; review after one cycle.")
    else: print("Frequent limit hits: compare Pro3 (10x) against value of time saved; quotas are unpublished.")
    return 0
if __name__=="__main__": sys.exit(main())
