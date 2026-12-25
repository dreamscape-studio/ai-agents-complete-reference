#!/usr/bin/env python3
"""Cosine similarity between word-frequency vectors of two texts

Usage: python3 cosine_word_frequency_similarity.py [--help] [options]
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
    cx=Counter(re.findall(r"[a-z0-9]+",a.first.lower())); cy=Counter(re.findall(r"[a-z0-9]+",a.second.lower()))
    dot=sum(cx[w]*cy[w] for w in cx.keys()&cy.keys())
    nx=math.sqrt(sum(v*v for v in cx.values())); ny=math.sqrt(sum(v*v for v in cy.values()))
    return f"cosine similarity: {dot/(nx*ny):.6f}\nshared terms: {sorted(cx.keys()&cy.keys())}" 


def main():
    p = argparse.ArgumentParser(description='Cosine similarity between word-frequency vectors of two texts')
    p.add_argument("--first", type=str, default='data data science models data', help='First text')
    p.add_argument("--second", type=str, default='data models models science', help='Second text')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
