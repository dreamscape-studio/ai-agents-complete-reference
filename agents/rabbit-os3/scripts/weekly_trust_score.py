#!/usr/bin/env python3
"""Compute a weekly trust score and widen/hold/narrow decision.

Original utility for the rabbit OS3 reference (MIT). Safe, offline,
standard library only; read-only unless an output path is given.
"""

import argparse, sys
def main():
    p=argparse.ArgumentParser(description="Weekly trust score (each 0-2)")
    for name in ("accuracy","gates","cost","evidence"): p.add_argument("--"+name,type=int,choices=[0,1,2],required=True)
    p.add_argument("--breach",action="store_true",help="any approval-gate breach this week"); a=p.parse_args()
    total=a.accuracy+a.gates+a.cost+a.evidence
    decision="narrow" if a.breach or total<=4 else ("widen one scope" if total>=7 else "hold")
    print(f"score {total}/8; decision: {decision}")
    return 0
if __name__=="__main__": sys.exit(main())
