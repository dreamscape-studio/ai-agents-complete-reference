#!/usr/bin/env python3
"""Reverse word order while keeping punctuation in place

Usage: python3 reverse_words_keep_punctuation.py [--help] [options]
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
    words=re.findall(r"[A-Za-z']+",a.text); rev=list(reversed(words)); it=iter(rev)
    out=re.sub(r"[A-Za-z']+",lambda m: next(it),a.text)
    return f"original: {a.text}\nreversed words: {out}" 


def main():
    p = argparse.ArgumentParser(description='Reverse word order while keeping punctuation in place')
    p.add_argument("--text", type=str, default='Hello, brave new world!', help='Sentence')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
