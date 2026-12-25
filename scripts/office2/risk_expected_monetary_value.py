#!/usr/bin/env python3
"""Expected monetary value of a risk register

Usage: python3 risk_expected_monetary_value.py [--help] [options]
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
    rows=[]; total=0
    for r in a.risks.split(","):
        name,prob,impact=r.split(":"); emv=float(prob)/100*float(impact); total+=emv
        rows.append(f"{name}: {prob}% x {impact} = EMV {emv:.2f}")
    return "\n".join(rows)+f"\ntotal contingency (sum EMV): {total:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Expected monetary value of a risk register')
    p.add_argument("--risks", type=str, default='Delay:30:20000,Outage:10:50000,Scope:50:8000', help='name:probability%:impact pairs')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
