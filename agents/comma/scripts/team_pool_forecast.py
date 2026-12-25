#!/usr/bin/env python3
"""Forecast a shared team credit pool exhaustion date.

Original utility for the Comma reference (MIT). Safe, standard library only,
no network access, no writes unless explicitly stated. Comma credits are
documented as 1,000 = $1 with no rollover (snapshot 2026-12-25).
"""

import argparse,datetime
def main():
    p=argparse.ArgumentParser(description="Forecast shared pool exhaustion. Documented Team Workspace pool: 80,000 credits/seat/month (2026-12-25 snapshot).")
    p.add_argument("--seats",type=int,required=True); p.add_argument("--used",type=float,required=True)
    p.add_argument("--days-elapsed",type=float,required=True); args=p.parse_args()
    pool=80000*args.seats; remaining=pool-args.used; rate=args.used/args.days_elapsed if args.days_elapsed else 0
    print(f"pool={pool} used={args.used:.0f} remaining={remaining:.0f} credits (${remaining/1000:.2f})")
    if rate: print(f"burn={rate:.0f}/day exhaustion_in={remaining/rate:.1f} days approx {datetime.date.today()+datetime.timedelta(days=remaining/rate)}")
if __name__=="__main__": main()
