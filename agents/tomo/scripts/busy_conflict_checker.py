#!/usr/bin/env python3
"""Find overlaps in busy intervals. Offline helper for Tomo users; no network, no credentials, stdlib only."""
import argparse, datetime

def compute(x):
    ws=sorted(tuple(int(v) for v in p.split('-')) for p in x.split(','))
    conflicts=[f'{a}-{b} overlaps {c}-{d}' for (a,b),(c,d) in zip(ws,ws[1:]) if c<b]
    return '\n'.join(conflicts) if conflicts else 'no overlaps'

def main():
    parser=argparse.ArgumentParser(description="Find overlaps in busy intervals. Input: busy intervals like 9-10,9-11,13-14.")
    parser.add_argument("input", help="busy intervals like 9-10,9-11,13-14")
    args=parser.parse_args()
    print(compute(args.input))

if __name__=="__main__":
    main()
