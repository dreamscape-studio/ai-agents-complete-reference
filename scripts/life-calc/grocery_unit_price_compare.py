#!/usr/bin/env python3
"""Compare grocery pack sizes by price per 100g

Usage: python3 grocery_unit_price_compare.py [--help] [options]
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
    for p in a.packs.split(","):
        name,grams,price=p.split(":"); per100=float(price)/float(grams)*100
        rows.append((per100,f"{name}: {per100:.3f} per 100g"))
    rows.sort()
    return "\n".join(r for _,r in rows)+f"\ncheapest: {rows[0][1].split(':')[0]}" 


def main():
    p = argparse.ArgumentParser(description='Compare grocery pack sizes by price per 100g')
    p.add_argument("--packs", type=str, default='Small:400:3.20,Large:1000:6.90,Family:2500:15.50', help='name:grams:price triples')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
