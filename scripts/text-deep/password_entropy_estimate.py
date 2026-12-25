#!/usr/bin/env python3
"""Estimate password entropy from character-class pool size (demo input)

Usage: python3 password_entropy_estimate.py [--help] [options]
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
    p=a.password; pool=0
    for pattern,size in [(r"[a-z]",26),(r"[A-Z]",26),(r"[0-9]",10),(r"[^A-Za-z0-9]",33)]:
        if re.search(pattern,p): pool+=size
    bits=len(p)*math.log2(pool) if pool else 0
    band="weak" if bits<40 else ("fair" if bits<60 else ("strong" if bits<90 else "very strong"))
    return f"length: {len(p)}\npool size: {pool}\nentropy bits approx: {bits:.1f} ({band})" 


def main():
    p = argparse.ArgumentParser(description='Estimate password entropy from character-class pool size (demo input)')
    p.add_argument("--password", type=str, default='CorrectHorse9!', help='Demo password to assess')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
