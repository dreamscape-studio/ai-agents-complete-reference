#!/usr/bin/env python3
"""Income tax across progressive brackets with marginal and effective rates

Usage: python3 progressive_tax_brackets.py [--help] [options]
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
    brackets=[(10000,0.0),(30000,0.10),(40000,0.20),(float("inf"),0.30)]
    remaining=a.income; tax=0; rows=[]
    for width,rate in brackets:
        chunk=min(remaining,width)
        if chunk<=0: break
        tax+=chunk*rate; rows.append(f"{chunk:.2f} at {rate*100:.0f}% = {chunk*rate:.2f}"); remaining-=chunk
    return "\n".join(rows)+f"\ntotal tax: {tax:.2f}\neffective rate: {tax/a.income*100:.2f}%\nnet: {a.income-tax:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Income tax across progressive brackets with marginal and effective rates')
    p.add_argument("--income", type=float, default=85000.0, help='Taxable income')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
