#!/usr/bin/env python3
"""Compare currency exchange offers after fees and rate spread

Usage: python3 currency_exchange_fee_compare.py [--help] [options]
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
    rows=[]
    for offer in a.offers.split(","):
        name,rate,fee=offer.split(":"); got=(a.amount-float(fee))*float(rate)
        rows.append((got,f"{name}: receives {got:.2f}"))
    rows.sort(reverse=True)
    return "\n".join(r for _,r in rows)+f"\nbest: {rows[0][1].split(':')[0]}" 


def main():
    p = argparse.ArgumentParser(description='Compare currency exchange offers after fees and rate spread')
    p.add_argument("--amount", type=float, default=500.0, help='Amount to exchange')
    p.add_argument("--offers", type=str, default='Bank:0.92:5,Kiosk:0.89:0,App:0.915:2.5', help='name:rate:fee triples')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
