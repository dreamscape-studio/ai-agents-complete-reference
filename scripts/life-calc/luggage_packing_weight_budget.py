#!/usr/bin/env python3
"""Packing weight budget against an airline baggage allowance

Usage: python3 luggage_packing_weight_budget.py [--help] [options]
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
    items=[(k,float(v)) for k,v in (x.split(":") for x in a.items.split(","))]
    total=sum(v for _,v in items)
    return "\n".join(f"{k}: {v} kg" for k,v in items)+f"\ntotal: {total:.2f} kg\nremaining allowance: {a.allowance_kg-total:.2f} kg" 


def main():
    p = argparse.ArgumentParser(description='Packing weight budget against an airline baggage allowance')
    p.add_argument("--allowance-kg", type=float, default=23.0, help='Allowance kg')
    p.add_argument("--items", type=str, default='clothes:9,shoes:2.5,toiletries:1.2,books:3,gifts:4', help='name:kg pairs')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
