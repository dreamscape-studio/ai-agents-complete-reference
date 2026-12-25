#!/usr/bin/env python3
"""Luhn checksum validation for a card-like number (demo digits only)

Usage: python3 luhn_card_number_check.py [--help] [options]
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
    d=[int(c) for c in a.number if c.isdigit()]; total=0
    for idx,ch in enumerate(reversed(d)):
        v=ch*2 if idx%2==1 else ch
        total+=v-9 if v>9 else v
    return f"digits: {len(d)}\nluhn sum: {total}\nvalid: {total%10==0}" 


def main():
    p = argparse.ArgumentParser(description='Luhn checksum validation for a card-like number (demo digits only)')
    p.add_argument("--number", type=str, default='4242 4242 4242 4242', help='Number to check')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
