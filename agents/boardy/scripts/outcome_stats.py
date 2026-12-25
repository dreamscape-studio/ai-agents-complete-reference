#!/usr/bin/env python3
"""Compute opt-in and meeting rates from a tracker CSV.

Unofficial helper for the Boardy reference. Local only: no network,
no credentials, no destructive actions. Checked 2026-12-25.
"""
import argparse, csv, json, os, re
from collections import Counter
from datetime import date

def main():
    p=argparse.ArgumentParser(description="Compute opt-in and meeting rates from a tracker CSV.")
    p.add_argument("csv_file");a=p.parse_args();rows=list(csv.DictReader(open(a.csv_file,encoding="utf-8")))
    def n(s): return sum(1 for r in rows if (r.get("status") or "").lower()==s)
    total=len(rows) or 1
    print(f"total={len(rows)} opted_in={n('opted_in')} met={n('met')} declined={n('declined')}")
    print(f"meeting_rate={(n('met')/total)*100:.1f}%")

if __name__=="__main__":
    main()
