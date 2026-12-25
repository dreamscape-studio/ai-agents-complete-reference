#!/usr/bin/env python3
"""Split a VAT-inclusive price into net amount and VAT

Usage: python3 vat_inclusive_split.py [--help] [options]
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
    net=a.gross/(1+a.vat_rate/100); vat=a.gross-net
    return f"net: {net:.2f}\nVAT: {vat:.2f}\ncheck gross: {net+vat:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Split a VAT-inclusive price into net amount and VAT')
    p.add_argument("--gross", type=float, default=1200.0, help='Gross price including VAT')
    p.add_argument("--vat-rate", type=float, default=20.0, help='VAT rate percent')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
