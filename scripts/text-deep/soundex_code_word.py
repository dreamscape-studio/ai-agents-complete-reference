#!/usr/bin/env python3
"""American Soundex code for a surname

Usage: python3 soundex_code_word.py [--help] [options]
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
    codes=dict.fromkeys("bfpv","1"); codes.update(dict.fromkeys("cgjkqsxz","2"))
    codes.update(dict.fromkeys("dt","3")); codes["l"]="4"; codes.update(dict.fromkeys("mn","5")); codes["r"]="6"
    w=re.sub(r"[^A-Za-z]","",a.word).upper(); digits=[]; prev=codes.get(w[0].lower(),"")
    for ch in w[1:]:
        c=codes.get(ch.lower(),"")
        if c and c!=prev: digits.append(c)
        if ch not in "HW": prev=c
    return f"soundex: {(w[0]+''.join(digits)+'000')[:4]}" 


def main():
    p = argparse.ArgumentParser(description='American Soundex code for a surname')
    p.add_argument("--word", type=str, default='Ashcraft', help='Word to encode')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
