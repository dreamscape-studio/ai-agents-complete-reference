#!/usr/bin/env python3
"""Longest common substring of two strings via dynamic programming

Usage: python3 longest_common_substring.py [--help] [options]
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
    x,y=a.first,a.second; best=""; prev=[0]*(len(y)+1)
    for i1 in range(1,len(x)+1):
        cur=[0]*(len(y)+1)
        for j1 in range(1,len(y)+1):
            if x[i1-1]==y[j1-1]:
                cur[j1]=prev[j1-1]+1
                if cur[j1]>len(best): best=x[i1-cur[j1]:i1]
        prev=cur
    return f"longest common substring: {best!r}\nlength: {len(best)}" 


def main():
    p = argparse.ArgumentParser(description='Longest common substring of two strings via dynamic programming')
    p.add_argument("--first", type=str, default='xxabcdyy', help='First string')
    p.add_argument("--second", type=str, default='zzabcqabcd', help='Second string')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
