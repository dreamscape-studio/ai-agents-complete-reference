#!/usr/bin/env python3
"""Step goal progress from daily counts. Offline helper for Tomo users; no network, no credentials, stdlib only."""
import argparse, datetime

def compute(x):
    g,rest=x.split(';'); g=int(g); counts=[int(v) for v in rest.split(',')]
    return f'days_met={sum(1 for c in counts if c>=g)}/{len(counts)} average={sum(counts)/len(counts):.0f}'

def main():
    parser=argparse.ArgumentParser(description="Step goal progress from daily counts. Input: daily goal, then counts after a semicolon.")
    parser.add_argument("input", help="daily goal, then counts after a semicolon")
    args=parser.parse_args()
    print(compute(args.input))

if __name__=="__main__":
    main()
