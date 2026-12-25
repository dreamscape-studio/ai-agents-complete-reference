#!/usr/bin/env python3
"""Total value of a coin jar from counts by denomination

Usage: python3 coin_jar_value_count.py [--help] [options]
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
    total=0; count=0; rows=[]
    for pair in a.coins.split(","):
        denom,n=pair.split(":"); value=float(denom)*int(n); total+=value; count+=int(n)
        rows.append(f"{denom} x {n} = {value:.2f}")
    return "\n".join(rows)+f"\ncoins: {count}\ntotal value: {total:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Total value of a coin jar from counts by denomination')
    p.add_argument("--coins", type=str, default='2.00:14,1.00:23,0.50:31,0.20:40,0.10:55,0.05:62', help='denomination:count pairs')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
