#!/usr/bin/env python3
"""Check 5-7-5 syllable counts for three haiku lines (heuristic)

Usage: python3 haiku_syllable_check.py [--help] [options]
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
    def syl(line):
        total=0
        for w in re.findall(r"[a-z']+",line.lower()):
            groups=len(re.findall(r"[aeiouy]+",w))
            if w.endswith("e") and groups>1: groups-=1
            total+=max(1,groups)
        return total
    counts=[syl(l) for l in a.lines.split(";")]
    return f"syllable counts: {counts}\n5-7-5: {counts==[5,7,5]}" 


def main():
    p = argparse.ArgumentParser(description='Check 5-7-5 syllable counts for three haiku lines (heuristic)')
    p.add_argument("--lines", type=str, default='an old silent pond;a frog jumps into the pond;splash silence again', help='Lines separated by ;')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
