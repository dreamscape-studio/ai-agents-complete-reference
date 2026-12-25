#!/usr/bin/env python3
"""Compute current and longest streak from YYYY-MM-DD dates. Offline helper for Tomo users; no network, no credentials, stdlib only."""
import argparse, datetime

def compute(dates):
    ds=sorted({datetime.date.fromisoformat(d.strip()) for d in dates.split(',') if d.strip()})
    if not ds: return 'no dates'
    longest=cur=1
    for a,b in zip(ds,ds[1:]):
        cur=cur+1 if (b-a).days==1 else 1; longest=max(longest,cur)
    return f'days={len(ds)} longest_streak={longest} last={ds[-1]}'

def main():
    parser=argparse.ArgumentParser(description="Compute current and longest streak from YYYY-MM-DD dates. Input: dates: comma-separated YYYY-MM-DD.")
    parser.add_argument("input", help="dates: comma-separated YYYY-MM-DD")
    args=parser.parse_args()
    print(compute(args.input))

if __name__=="__main__":
    main()
