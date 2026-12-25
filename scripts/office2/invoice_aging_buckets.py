#!/usr/bin/env python3
"""Age open invoices into 0-30, 31-60, 61-90 and 90+ day buckets

Usage: python3 invoice_aging_buckets.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Source: original
Licence: MIT
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse
import math
import re
import statistics
from collections import Counter
from datetime import date, timedelta


def run(a):
    buckets={"0-30":0.0,"31-60":0.0,"61-90":0.0,"90+":0.0}
    for pair in a.invoices.split(","):
        amt,days=pair.split(":"); amt,days=float(amt),int(days)
        key="0-30" if days<=30 else ("31-60" if days<=60 else ("61-90" if days<=90 else "90+"))
        buckets[key]+=amt
    total=sum(buckets.values())
    return "\n".join(f"{k} days: {v:.2f} ({v/total*100:.1f}%)" for k,v in buckets.items())+f"\ntotal open: {total:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Age open invoices into 0-30, 31-60, 61-90 and 90+ day buckets')
    p.add_argument("--invoices", type=str, default='500:10,1200:45,800:75,2000:120,300:5', help='amount:days outstanding pairs')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
