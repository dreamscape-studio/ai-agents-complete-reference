#!/usr/bin/env python3
"""Balance help given vs received from a local CSV ledger.

Unofficial helper for the Boardy reference. Local only: no network,
no credentials, no destructive actions. Checked 2026-12-25.
"""
import argparse, csv, json, os, re
from collections import Counter
from datetime import date

def main():
    p=argparse.ArgumentParser(description="Balance help given vs received from a local CSV ledger.")
    p.add_argument("csv_file");a=p.parse_args();given=received=0
    for r in csv.DictReader(open(a.csv_file,encoding="utf-8")):
        if (r.get("direction") or "").lower()=="given": given+=1
        elif (r.get("direction") or "").lower()=="received": received+=1
    print(f"given={given} received={received} balance={given-received}")

if __name__=="__main__":
    main()
