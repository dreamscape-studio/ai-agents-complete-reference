#!/usr/bin/env python3
"""Score a week of proof replies. Offline helper for Tomo users; no network, no credentials, stdlib only."""
import argparse, datetime

def compute(x):
    v=[int(i) for i in x.split(',')]; return f'proof_days={sum(v)}/{len(v)} score={100*sum(v)/len(v):.0f}%'

def main():
    parser=argparse.ArgumentParser(description="Score a week of proof replies. Input: 7 values of 1/0 for proof replies.")
    parser.add_argument("input", help="7 values of 1/0 for proof replies")
    args=parser.parse_args()
    print(compute(args.input))

if __name__=="__main__":
    main()
