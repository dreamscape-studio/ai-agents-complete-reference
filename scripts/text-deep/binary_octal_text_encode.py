#!/usr/bin/env python3
"""Encode text as binary and octal byte groups and decode the binary back

Usage: python3 binary_octal_text_encode.py [--help] [options]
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
    data=a.text.encode()
    bin_s=" ".join(f"{b:08b}" for b in data); oct_s=" ".join(f"{b:03o}" for b in data)
    back=bytes(int(x,2) for x in bin_s.split()).decode()
    return f"binary: {bin_s}\noctal: {oct_s}\ndecoded: {back}" 


def main():
    p = argparse.ArgumentParser(description='Encode text as binary and octal byte groups and decode the binary back')
    p.add_argument("--text", type=str, default='Hi!', help='Text')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
