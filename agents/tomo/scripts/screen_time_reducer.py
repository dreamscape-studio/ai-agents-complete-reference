#!/usr/bin/env python3
"""Plan a weekly screen-time reduction path. Offline helper for Tomo users; no network, no credentials, stdlib only."""
import argparse, datetime

def compute(x):
    c,t,w=[float(v) for v in x.split(',')]; step=(c-t)/w
    return '\n'.join(f'week {i+1}: {c-step*(i+1):.0f} min/day' for i in range(int(w)))

def main():
    parser=argparse.ArgumentParser(description="Plan a weekly screen-time reduction path. Input: current daily minutes, target minutes, weeks.")
    parser.add_argument("input", help="current daily minutes, target minutes, weeks")
    args=parser.parse_args()
    print(compute(args.input))

if __name__=="__main__":
    main()
