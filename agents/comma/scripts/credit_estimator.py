#!/usr/bin/env python3
"""Estimate Comma credit burn and expiry risk.

Original utility for the Comma reference (MIT). Safe, standard library only,
no network access, no writes unless explicitly stated. Comma credits are
documented as 1,000 = $1 with no rollover (snapshot 2026-12-25).
"""

import argparse
def main():
    p=argparse.ArgumentParser(description="Estimate credit burn, dollar equivalent and expiry waste.")
    p.add_argument("--balance",type=float,required=True,help="credits remaining")
    p.add_argument("--daily-burn",type=float,required=True,help="average credits used per day")
    p.add_argument("--days-left",type=int,required=True,help="days until credits expire (no rollover)")
    a=p.add_argument_group(); args=p.parse_args()
    projected=args.daily_burn*args.days_left
    waste=max(0.0,args.balance-projected); shortfall=max(0.0,projected-args.balance)
    print(f"balance={args.balance:.0f} credits (${args.balance/1000:.2f} at documented 1000=$1)")
    print(f"projected_use={projected:.0f} credits over {args.days_left} days")
    print(f"expiry_waste={waste:.0f} credits (${waste/1000:.2f})" if waste else "expiry_waste=0")
    print(f"shortfall={shortfall:.0f} credits; exhaustion in {args.balance/args.daily_burn:.1f} days" if shortfall and args.daily_burn else "shortfall=0")
if __name__=="__main__": main()
