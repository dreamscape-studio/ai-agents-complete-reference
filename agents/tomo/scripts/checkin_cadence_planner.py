#!/usr/bin/env python3
"""Plan check-in times inside an active window. Offline helper for Tomo users; no network, no credentials, stdlib only."""
import argparse, datetime

def compute(x):
    a,b,n=[int(v) for v in x.split(',')]
    if n<=1: return f'{a:02d}:00'
    return ', '.join(f'{int(a+(b-a)*i/(n-1)):02d}:{int(((a+(b-a)*i/(n-1))%1)*60):02d}' for i in range(n))

def main():
    parser=argparse.ArgumentParser(description="Plan check-in times inside an active window. Input: start hour, end hour, check-ins per day.")
    parser.add_argument("input", help="start hour, end hour, check-ins per day")
    args=parser.parse_args()
    print(compute(args.input))

if __name__=="__main__":
    main()
