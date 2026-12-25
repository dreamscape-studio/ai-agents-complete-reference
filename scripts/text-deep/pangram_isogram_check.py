#!/usr/bin/env python3
"""Check whether a sentence is a pangram and/or an isogram

Usage: python3 pangram_isogram_check.py [--help] [options]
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
    letters=[c for c in a.text.lower() if c.isalpha()]
    missing=sorted(set("abcdefghijklmnopqrstuvwxyz")-set(letters))
    return f"letters: {len(letters)} distinct: {len(set(letters))}\npangram: {not missing} (missing {missing})\nisogram: {len(letters)==len(set(letters))}" 


def main():
    p = argparse.ArgumentParser(description='Check whether a sentence is a pangram and/or an isogram')
    p.add_argument("--text", type=str, default='the quick brown fox jumps over a lazy dog', help='Text')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
