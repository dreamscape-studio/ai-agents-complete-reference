#!/usr/bin/env python3
"""Convert between an integer and Roman numerals

Usage: python3 roman_numeral_bidirectional.py [--help] [options]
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
    table=[(1000,"M"),(900,"CM"),(500,"D"),(400,"CD"),(100,"C"),(90,"XC"),(50,"L"),(40,"XL"),(10,"X"),(9,"IX"),(5,"V"),(4,"IV"),(1,"I")]
    n=a.number; out=""
    for v,sym in table:
        while n>=v: out+=sym; n-=v
    vals=dict(I=1,V=5,X=10,L=50,C=100,D=500,M=1000); total=0; prev=0
    for ch in reversed(a.roman.upper()):
        v=vals[ch]; total=total-v if v<prev else total+v; prev=max(prev,v)
    return f"{a.number} in roman: {out}\n{a.roman} as integer: {total}" 


def main():
    p = argparse.ArgumentParser(description='Convert between an integer and Roman numerals')
    p.add_argument("--number", type=int, default=2026, help='Integer 1..3999')
    p.add_argument("--roman", type=str, default='MMXXVI', help='Roman numeral to parse')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
