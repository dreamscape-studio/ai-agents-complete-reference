#!/usr/bin/env python3
"""Suggest dictionary words within a small edit distance of a typo

Usage: python3 spell_suggestions_edit_distance.py [--help] [options]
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
    def dist(x,y):
        dp=list(range(len(y)+1))
        for i1,cx in enumerate(x,1):
            prev,dp[0]=dp[0],i1
            for j1,cy in enumerate(y,1):
                cur=dp[j1]; dp[j1]=min(dp[j1]+1,dp[j1-1]+1,prev+(cx!=cy)); prev=cur
        return dp[-1]
    ranked=sorted(((dist(a.word,w),w) for w in a.dictionary.split(",")),key=lambda t:t[0])
    return "\n".join(f"{w}: distance {d}" for d,w in ranked[:4])


def main():
    p = argparse.ArgumentParser(description='Suggest dictionary words within a small edit distance of a typo')
    p.add_argument("--word", type=str, default='recieve', help='Possibly misspelled word')
    p.add_argument("--dictionary", type=str, default='receive,recipe,relieve,believe,deceive,receipt', help='Comma-separated dictionary')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
