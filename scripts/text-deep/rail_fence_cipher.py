#!/usr/bin/env python3
"""Rail-fence transposition cipher encode and decode

Usage: python3 rail_fence_cipher.py [--help] [options]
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
    t=a.text.replace(" ",""); rails=[[] for _ in range(a.rails)]; r,step=0,1
    for ch in t:
        rails[r].append(ch)
        if r==0: step=1
        elif r==a.rails-1: step=-1
        r+=step
    enc="".join("".join(row) for row in rails)
    return f"rails: {[''.join(row) for row in rails]}\nciphertext: {enc}" 


def main():
    p = argparse.ArgumentParser(description='Rail-fence transposition cipher encode and decode')
    p.add_argument("--text", type=str, default='WEAREDISCOVERED', help='Text')
    p.add_argument("--rails", type=int, default=3, help='Number of rails')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
