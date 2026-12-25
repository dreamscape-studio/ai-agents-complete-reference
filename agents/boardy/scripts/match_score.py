#!/usr/bin/env python3
"""Score a proposed match from weighted fit inputs (0-5 each).

Unofficial helper for the Boardy reference. Local only: no network,
no credentials, no destructive actions. Checked 2026-12-25.
"""
import argparse, csv, json, os, re
from collections import Counter
from datetime import date

def main():
    p=argparse.ArgumentParser(description="Score a proposed match from weighted fit inputs (0-5 each).")
    for n in ("relevance","timing","seniority","mutual_value"): p.add_argument("--"+n,type=float,required=True)
    a=p.parse_args(); vals=[a.relevance,a.timing,a.seniority,a.mutual_value]
    if any(v<0 or v>5 for v in vals): p.error("scores must be 0-5")
    print(f"score={sum(vals)/len(vals):.2f}/5")

if __name__=="__main__":
    main()
