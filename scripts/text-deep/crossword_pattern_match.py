#!/usr/bin/env python3
"""Match words against a crossword pattern with ? wildcards

Usage: python3 crossword_pattern_match.py [--help] [options]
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
    rx=re.compile("^"+re.escape(a.pattern).replace(r"\?",".")+"$",re.I)
    hits=[w for w in a.wordlist.split(",") if rx.match(w)]
    return f"pattern: {a.pattern}\nmatches: {hits}" 


def main():
    p = argparse.ArgumentParser(description='Match words against a crossword pattern with ? wildcards')
    p.add_argument("--pattern", type=str, default='c?t', help='Pattern, ? = any letter')
    p.add_argument("--wordlist", type=str, default='cat,cot,cut,dog,cats,act', help='Comma-separated words')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
