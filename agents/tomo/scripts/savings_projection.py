#!/usr/bin/env python3
"""Project savings to a target with per-payday deposits. Offline helper for Tomo users; no network, no credentials, stdlib only."""
import argparse, datetime

def compute(x):
    t,s,p,n=[float(v) for v in x.split(',')]; total=s+p*n
    return f'projected={total:.2f} target={t:.2f} shortfall={max(0,t-total):.2f} needed_per_payday={max(0,(t-s)/n) if n else 0:.2f}'

def main():
    parser=argparse.ArgumentParser(description="Project savings to a target with per-payday deposits. Input: target, saved, per-payday deposit, paydays left.")
    parser.add_argument("input", help="target, saved, per-payday deposit, paydays left")
    args=parser.parse_args()
    print(compute(args.input))

if __name__=="__main__":
    main()
