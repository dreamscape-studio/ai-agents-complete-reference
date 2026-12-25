#!/usr/bin/env python3
"""Spell an integer in English words (under one billion)

Usage: python3 number_to_english_words.py [--help] [options]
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
    ones=["zero","one","two","three","four","five","six","seven","eight","nine","ten","eleven","twelve","thirteen","fourteen","fifteen","sixteen","seventeen","eighteen","nineteen"]
    tens=["","","twenty","thirty","forty","fifty","sixty","seventy","eighty","ninety"]
    def under1000(n):
        parts=[]
        if n>=100: parts.append(ones[n//100]+" hundred"); n%=100
        if n>=20: parts.append(tens[n//10]+("-"+ones[n%10] if n%10 else ""))
        elif n: parts.append(ones[n])
        return " ".join(parts)
    n=a.number; sign="minus " if n<0 else ""; n=abs(n); chunks=[]
    for scale,name in [(10**6,"million"),(10**3,"thousand"),(1,"")]:
        q,n=divmod(n,scale)
        if q: chunks.append(under1000(q)+(" "+name if name else ""))
    return sign+(" ".join(chunks) or "zero")


def main():
    p = argparse.ArgumentParser(description='Spell an integer in English words (under one billion)')
    p.add_argument("--number", type=int, default=1234567, help='Integer')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
