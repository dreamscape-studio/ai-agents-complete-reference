#!/usr/bin/env python3
"""Title-case a headline keeping small words lowercase

Usage: python3 headline_small_words_title.py [--help] [options]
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
    small={"a","an","the","and","or","of","to","in","on","for","with"}
    words=a.text.lower().split()
    out=[w if (k and w in small) else w.capitalize() for k,w in enumerate(words)]
    return " ".join(out)


def main():
    p = argparse.ArgumentParser(description='Title-case a headline keeping small words lowercase')
    p.add_argument("--text", type=str, default='the lord of the rings and the return of the king', help='Headline')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
