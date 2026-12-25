#!/usr/bin/env python3
"""Most frequent word bigrams and trigrams in a text

Usage: python3 bigram_trigram_counts.py [--help] [options]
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
    w=re.findall(r"[a-z']+",a.text.lower())
    bi=Counter(zip(w,w[1:])); tri=Counter(zip(w,w[1:],w[2:]))
    return f"bigrams: {bi.most_common(5)}\ntrigrams: {tri.most_common(5)}" 


def main():
    p = argparse.ArgumentParser(description='Most frequent word bigrams and trigrams in a text')
    p.add_argument("--text", type=str, default='the cat sat on the mat and the cat slept on the rug', help='Text')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
