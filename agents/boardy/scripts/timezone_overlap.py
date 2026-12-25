#!/usr/bin/env python3
"""Find overlapping humane hours between two UTC offsets.

Unofficial helper for the Boardy reference. Local only: no network,
no credentials, no destructive actions. Checked 2026-12-25.
"""
import argparse, csv, json, os, re
from collections import Counter
from datetime import date

def main():
    p=argparse.ArgumentParser(description="Find overlapping humane hours between two UTC offsets.")
    p.add_argument("--offset-a",type=float,required=True);p.add_argument("--offset-b",type=float,required=True);a=p.parse_args()
    for h in range(24):
        la=(h+a.offset_a)%24;lb=(h+a.offset_b)%24
        if 9<=la<17 and 9<=lb<17: print(f"{h:02d}:00 UTC = {la:.0f}:00 / {lb:.0f}:00 local")

if __name__=="__main__":
    main()
