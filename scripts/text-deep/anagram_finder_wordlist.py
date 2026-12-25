#!/usr/bin/env python3
"""Find anagrams of a word inside a word list

Usage: python3 anagram_finder_wordlist.py [--help] [options]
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
    key=sorted(a.word.lower())
    hits=[w for w in a.wordlist.split(",") if sorted(w.lower())==key and w.lower()!=a.word.lower()]
    return f"anagrams of {a.word}: {hits}" 


def main():
    p = argparse.ArgumentParser(description='Find anagrams of a word inside a word list')
    p.add_argument("--word", type=str, default='listen', help='Target word')
    p.add_argument("--wordlist", type=str, default='silent,enlist,banana,tinsel,hello,inlets', help='Comma-separated words')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
