#!/usr/bin/env python3
"""Net present value and discounted payback of a cash-flow series

Usage: python3 npv_cashflows_discount.py [--help] [options]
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
    fl=[float(x) for x in a.flows.split(",")]
    npv=sum(cf/(1+a.rate)**t for t,cf in enumerate(fl)); cum=0; payback="not within horizon"
    for t,cf in enumerate(fl):
        cum+=cf/(1+a.rate)**t
        if cum>=0 and payback.startswith("not"): payback=f"year {t}"
    return f"NPV: {npv:.2f}\ndiscounted payback: {payback}" 


def main():
    p = argparse.ArgumentParser(description='Net present value and discounted payback of a cash-flow series')
    p.add_argument("--flows", type=str, default='-1000,300,400,500,400', help='Cash flows from year 0')
    p.add_argument("--rate", type=float, default=0.08, help='Discount rate')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
