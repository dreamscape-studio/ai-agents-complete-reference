#!/usr/bin/env python3
"""Estimate Lindy phone credit use. Rate is an input; documented from 25 credits/minute."""
import argparse
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--minutes",type=float,required=True)
    p.add_argument("--credits-per-minute",type=float,default=25.0,help="verify in Billing")
    p.add_argument("--calls",type=int,default=1)
    a=p.parse_args(); total=a.minutes*a.calls*a.credits_per_minute
    print(f"{a.calls} call(s) x {a.minutes} min x {a.credits_per_minute} = {total:.0f} credits, plus number rental")
    return 0
if __name__=="__main__": raise SystemExit(main())
