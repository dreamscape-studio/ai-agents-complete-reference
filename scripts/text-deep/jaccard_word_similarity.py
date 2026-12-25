#!/usr/bin/env python3
"""Jaccard similarity of the word sets of two texts

Usage: python3 jaccard_word_similarity.py [--help] [options]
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
    x=set(re.findall(r"[a-z0-9]+",a.first.lower())); y=set(re.findall(r"[a-z0-9]+",a.second.lower()))
    return f"shared: {sorted(x&y)}\nonly first: {sorted(x-y)}\nonly second: {sorted(y-x)}\njaccard: {len(x&y)/len(x|y):.4f}" 


def main():
    p = argparse.ArgumentParser(description='Jaccard similarity of the word sets of two texts')
    p.add_argument("--first", type=str, default='the quick brown fox jumps', help='First text')
    p.add_argument("--second", type=str, default='the quick red fox leaps', help='Second text')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
