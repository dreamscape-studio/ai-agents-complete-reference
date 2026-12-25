#!/usr/bin/env python3
"""Estimate script mix of a text from Unicode block ranges

Usage: python3 script_detection_ratios.py [--help] [options]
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
    def script(c):
        o=ord(c)
        if o<128 and c.isalpha(): return "Latin"
        if 0x0600<=o<=0x06FF: return "Arabic"
        if 0x0400<=o<=0x04FF: return "Cyrillic"
        if 0x4E00<=o<=0x9FFF: return "CJK"
        if c.isdigit(): return "digit"
        return "other"
    cnt=Counter(script(c) for c in a.text if not c.isspace()); total=sum(cnt.values())
    return "\n".join(f"{k}: {v} ({v/total*100:.1f}%)" for k,v in cnt.most_common())


def main():
    p = argparse.ArgumentParser(description='Estimate script mix of a text from Unicode block ranges')
    p.add_argument("--text", type=str, default='Hello \u0645\u0631\u062d\u0628\u0627 123', help='Mixed text')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
