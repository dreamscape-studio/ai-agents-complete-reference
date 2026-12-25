#!/usr/bin/env python3
"""Plan a Town credit month: allowance, used, projected overage at a published rate.

Original MIT-licensed helper for the Town reference. Standard library only,
no network, no credentials. It plans/measures locally; it does not call Town.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta


def main():
    p=argparse.ArgumentParser(description="Project Town credit overage from usage so far")
    p.add_argument("--allowance",type=float,required=True,help="monthly credits included in plan")
    p.add_argument("--used",type=float,required=True,help="credits used so far")
    p.add_argument("--day",type=int,required=True,help="day of billing month (1-31)")
    p.add_argument("--days-in-month",type=int,default=30)
    p.add_argument("--overage-rate",type=float,default=0.044,help="USD per credit (Pro snapshot 2026-12-25; confirm current)")
    a=p.parse_args()
    if not 1<=a.day<=a.days_in_month: p.error("--day outside month")
    projected=a.used/a.day*a.days_in_month
    over=max(0.0,projected-a.allowance)
    print(f"used {a.used:.0f}/{a.allowance:.0f} ({a.used/a.allowance*100:.1f}%) on day {a.day}")
    print(f"projected month-end: {projected:.0f} credits; projected overage {over:.0f} = ${over*a.overage_rate:.2f}")
    print("unused credits do not roll over; scope down or upgrade before overage, not after")


if __name__ == "__main__":
    main()
