#!/usr/bin/env python3
"""Allocate a daily introduction cap across ranked asks.

Unofficial helper for the Boardy reference. Local only: no network,
no credentials, no destructive actions. Checked 2026-12-25.
"""
import argparse, csv, json, os, re
from collections import Counter
from datetime import date

def main():
    p=argparse.ArgumentParser(description="Allocate a daily introduction cap across ranked asks.")
    p.add_argument("--cap",type=int,required=True);p.add_argument("--asks",required=True,help="comma list in priority order");a=p.parse_args()
    asks=[x.strip() for x in a.asks.split(",") if x.strip()]
    for i,ask in enumerate(asks): print(("SEND " if i<a.cap else "WAIT ")+ask)

if __name__=="__main__":
    main()
