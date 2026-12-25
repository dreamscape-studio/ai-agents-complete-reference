#!/usr/bin/env python3
"""Keyword density of the top terms in a text

Usage: python3 keyword_density_report.py [--help] [options]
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
    w=re.findall(r"[a-z']+",a.text.lower()); cnt=Counter(w)
    rows=[f"{word}: {n} ({n/len(w)*100:.2f}%)" for word,n in cnt.most_common(a.top)]
    return f"total words: {len(w)}\n" + "\n".join(rows)


def main():
    p = argparse.ArgumentParser(description='Keyword density of the top terms in a text')
    p.add_argument("--text", type=str, default='offline tools help offline work and offline privacy', help='Text')
    p.add_argument("--top", type=int, default=5, help='Terms to show')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
