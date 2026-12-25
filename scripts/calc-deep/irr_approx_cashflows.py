#!/usr/bin/env python3
"""Approximate internal rate of return by bisection

Usage: python3 irr_approx_cashflows.py [--help] [options]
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
    npv=lambda r: sum(cf/(1+r)**t for t,cf in enumerate(fl))
    lo,hi=-0.9,5.0
    for _ in range(100):
        mid=(lo+hi)/2
        if npv(lo)*npv(mid)<=0: hi=mid
        else: lo=mid
    return f"IRR approx: {(lo+hi)/2*100:.4f}%\nNPV at IRR: {npv((lo+hi)/2):.6f}" 


def main():
    p = argparse.ArgumentParser(description='Approximate internal rate of return by bisection')
    p.add_argument("--flows", type=str, default='-1000,300,400,500,400', help='Cash flows from year 0')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
