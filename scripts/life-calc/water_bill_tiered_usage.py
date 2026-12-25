#!/usr/bin/env python3
"""Tiered water bill: first block cheaper, remainder at higher rate

Usage: python3 water_bill_tiered_usage.py [--help] [options]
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
    first=min(a.usage_m3,a.first_block_m3); rest=max(0,a.usage_m3-a.first_block_m3)
    total=first*a.rate1+rest*a.rate2+a.fixed_fee
    return f"first block: {first:.1f} m3 = {first*a.rate1:.2f}\nabove block: {rest:.1f} m3 = {rest*a.rate2:.2f}\nfixed: {a.fixed_fee:.2f}\ntotal: {total:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Tiered water bill: first block cheaper, remainder at higher rate')
    p.add_argument("--usage-m3", type=float, default=28.0, help='Usage cubic metres')
    p.add_argument("--first-block-m3", type=float, default=15.0, help='First block size m3')
    p.add_argument("--rate1", type=float, default=1.2, help='Rate per m3 first block')
    p.add_argument("--rate2", type=float, default=2.1, help='Rate per m3 above block')
    p.add_argument("--fixed-fee", type=float, default=9.0, help='Fixed monthly fee')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
