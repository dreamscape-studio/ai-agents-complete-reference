#!/usr/bin/env python3
"""Score a privacy checklist of yes/no answers. Offline helper for Tomo users; no network, no credentials, stdlib only."""
import argparse, datetime

def compute(x):
    v=[i.strip().lower() for i in x.split(',')]; yes=sum(1 for i in v if i=='yes')
    return f'yes={yes}/{len(v)} score={100*yes/len(v):.0f}%'

def main():
    parser=argparse.ArgumentParser(description="Score a privacy checklist of yes/no answers. Input: yes/no answers comma-separated.")
    parser.add_argument("input", help="yes/no answers comma-separated")
    args=parser.parse_args()
    print(compute(args.input))

if __name__=="__main__":
    main()
