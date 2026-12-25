#!/usr/bin/env python3
"""Unicode code points, names and categories for each character

Usage: python3 unicode_character_inspector.py [--help] [options]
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
    import unicodedata
    rows=[f"{c!r} U+{ord(c):04X} {unicodedata.name(c,'?')} category={unicodedata.category(c)}" for c in a.text]
    return "\n".join(rows)


def main():
    p = argparse.ArgumentParser(description='Unicode code points, names and categories for each character')
    p.add_argument("--text", type=str, default='Aé€', help='Text')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
