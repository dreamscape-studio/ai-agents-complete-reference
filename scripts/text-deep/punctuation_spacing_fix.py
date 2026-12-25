#!/usr/bin/env python3
"""Fix spacing around punctuation and collapse repeated marks

Usage: python3 punctuation_spacing_fix.py [--help] [options]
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
    out=re.sub(r"\s+([,.!?;:])",r"\1",a.text)
    out=re.sub(r"([,.!?;:])(?=[A-Za-z])",r"\1 ",out)
    out=re.sub(r"([!?])\1+",r"\1",out); out=re.sub(r"[ \t]+"," ",out)
    return out.strip()


def main():
    p = argparse.ArgumentParser(description='Fix spacing around punctuation and collapse repeated marks')
    p.add_argument("--text", type=str, default='Hello ,world !  This  is... fine ??', help='Text')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
