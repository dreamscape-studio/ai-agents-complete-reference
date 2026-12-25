#!/usr/bin/env python3
"""Longest common subsequence of two strings, reconstructed

Usage: python3 longest_common_subsequence.py [--help] [options]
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
    x,y=a.first,a.second; dp=[[0]*(len(y)+1) for _ in range(len(x)+1)]
    for i1 in range(len(x)):
        for j1 in range(len(y)):
            dp[i1+1][j1+1]=dp[i1][j1]+1 if x[i1]==y[j1] else max(dp[i1][j1+1],dp[i1+1][j1])
    i1,j1=len(x),len(y); out=[]
    while i1 and j1:
        if x[i1-1]==y[j1-1]: out.append(x[i1-1]); i1-=1; j1-=1
        elif dp[i1-1][j1]>=dp[i1][j1-1]: i1-=1
        else: j1-=1
    return f"LCS: {''.join(reversed(out))!r}\nlength: {dp[-1][-1]}" 


def main():
    p = argparse.ArgumentParser(description='Longest common subsequence of two strings, reconstructed')
    p.add_argument("--first", type=str, default='ABCBDAB', help='First string')
    p.add_argument("--second", type=str, default='BDCABA', help='Second string')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
