#!/usr/bin/env python3
"""Estimate sleep debt against a nightly target. Offline helper for Tomo users; no network, no credentials, stdlib only."""
import argparse, datetime

def compute(x):
    t,rest=x.split(';'); t=float(t); actual=[float(v) for v in rest.split(',')]
    return f'nights={len(actual)} debt_hours={sum(max(0,t-a) for a in actual):.1f} average={sum(actual)/len(actual):.2f}'

def main():
    parser=argparse.ArgumentParser(description="Estimate sleep debt against a nightly target. Input: nightly target hours, then actual hours comma-separated after a semicolon.")
    parser.add_argument("input", help="nightly target hours, then actual hours comma-separated after a semicolon")
    args=parser.parse_args()
    print(compute(args.input))

if __name__=="__main__":
    main()
