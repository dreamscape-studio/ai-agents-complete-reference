#!/usr/bin/env python3
"""Hamming distance between equal-length strings with mismatch positions

Usage: python3 hamming_distance_strings.py [--help] [options]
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
    if len(a.first)!=len(a.second): return "strings must have equal length"
    pos=[k for k,(x,y) in enumerate(zip(a.first,a.second)) if x!=y]
    return f"hamming distance: {len(pos)}\nmismatch positions (0-based): {pos}\nmatch ratio: {1-len(pos)/len(a.first):.4f}" 


def main():
    p = argparse.ArgumentParser(description='Hamming distance between equal-length strings with mismatch positions')
    p.add_argument("--first", type=str, default='karolin', help='First string')
    p.add_argument("--second", type=str, default='kathrin', help='Second string')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
