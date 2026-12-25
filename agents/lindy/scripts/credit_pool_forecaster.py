#!/usr/bin/env python3
"""Forecast when a Lindy shared credit pool empties. Offline; figures come from Billing."""
import argparse
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--pool",type=float,required=True,help="credits remaining (from Billing)")
    p.add_argument("--daily-burn",type=float,required=True,help="average credits used per day")
    p.add_argument("--days-left",type=float,required=True,help="days left in billing cycle")
    a=p.parse_args()
    if a.daily_burn<=0: print("daily burn must be positive"); return 2
    days=a.pool/a.daily_burn
    print(f"pool lasts {days:.1f} days; cycle needs {a.days_left:.1f} days")
    print("OK: pool covers cycle" if days>=a.days_left else f"SHORT: need {a.daily_burn*a.days_left-a.pool:.0f} more credits or lower burn")
    for pct in (50,75,90):
        print(f"alert at {pct}% used: {(100-pct)/100*a.pool:.0f} credits remaining")
    return 0
if __name__=="__main__": raise SystemExit(main())
