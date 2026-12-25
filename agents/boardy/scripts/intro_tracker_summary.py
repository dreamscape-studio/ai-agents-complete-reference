#!/usr/bin/env python3
"""Summarise a local CSV introduction tracker by status.

Unofficial helper for the Boardy reference. Local only: no network,
no credentials, no destructive actions. Checked 2026-12-25.
"""
import argparse, csv, json, os, re
from collections import Counter
from datetime import date

def main():
    p=argparse.ArgumentParser(description="Summarise a local CSV introduction tracker by status.")
    p.add_argument("csv_file");a=p.parse_args()
    rows=list(csv.DictReader(open(a.csv_file,encoding="utf-8")))
    counts=Counter((r.get("status") or "unknown").strip() for r in rows)
    print(f"total={len(rows)}")
    for k in sorted(counts): print(f"{k}={counts[k]}")

if __name__=="__main__":
    main()
