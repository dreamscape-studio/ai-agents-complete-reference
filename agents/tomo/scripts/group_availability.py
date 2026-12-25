#!/usr/bin/env python3
"""Intersect group members' available windows. Offline helper for Tomo users; no network, no credentials, stdlib only."""
import argparse, datetime

def compute(x):
    ws=[tuple(int(v) for v in p.split('-')) for p in x.split(',')]
    lo=max(w[0] for w in ws); hi=min(w[1] for w in ws)
    return f'common_window={lo}-{hi}' if lo<hi else 'no common window'

def main():
    parser=argparse.ArgumentParser(description="Intersect group members' available windows. Input: windows like 9-12,10-14,11-13 (one per person).")
    parser.add_argument("input", help="windows like 9-12,10-14,11-13 (one per person)")
    args=parser.parse_args()
    print(compute(args.input))

if __name__=="__main__":
    main()
