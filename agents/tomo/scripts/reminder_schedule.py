#!/usr/bin/env python3
"""Expand a recurring reminder into concrete dates. Offline helper for Tomo users; no network, no credentials, stdlib only."""
import argparse, datetime

def compute(x):
    d,e,c=x.split(','); start=datetime.date.fromisoformat(d.strip()); e=int(e); c=int(c)
    return '\n'.join(str(start+datetime.timedelta(days=e*i)) for i in range(c))

def main():
    parser=argparse.ArgumentParser(description="Expand a recurring reminder into concrete dates. Input: start YYYY-MM-DD, every N days, count.")
    parser.add_argument("input", help="start YYYY-MM-DD, every N days, count")
    args=parser.parse_args()
    print(compute(args.input))

if __name__=="__main__":
    main()
