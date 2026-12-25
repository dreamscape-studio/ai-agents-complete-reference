#!/usr/bin/env python3
"""Split a shared bill where each person ordered different items

Usage: python3 bill_split_uneven_items.py [--help] [options]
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
    people=[(k,float(v)) for k,v in (x.split(":") for x in a.items.split(","))]
    shared_each=a.shared/len(people); factor=1+a.tax_tip_percent/100
    rows=[f"{name}: {(amt+shared_each)*factor:.2f}" for name,amt in people]
    total=sum((amt+shared_each)*factor for _,amt in people)
    return "\n".join(rows)+f"\ngrand total: {total:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Split a shared bill where each person ordered different items')
    p.add_argument("--items", type=str, default='Ada:24,Grace:31,Alan:18', help='name:item total pairs')
    p.add_argument("--shared", type=float, default=30.0, help='Shared items total')
    p.add_argument("--tax-tip-percent", type=float, default=20.0, help='Tax plus tip percent')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
