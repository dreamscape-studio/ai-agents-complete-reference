#!/usr/bin/env python3
"""Tiered sales commission across attainment bands

Usage: python3 tiered_commission_payout.py [--help] [options]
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
    bands=[(50000,0.03),(50000,0.05),(float("inf"),0.08)]; remaining=a.sales; total=0; rows=[]
    for width,rate in bands:
        chunk=min(remaining,width)
        if chunk<=0: break
        total+=chunk*rate; rows.append(f"{chunk:.2f} at {rate*100:.0f}% = {chunk*rate:.2f}"); remaining-=chunk
    return "\n".join(rows)+f"\ntotal commission: {total:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Tiered sales commission across attainment bands')
    p.add_argument("--sales", type=float, default=135000.0, help='Sales amount')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
