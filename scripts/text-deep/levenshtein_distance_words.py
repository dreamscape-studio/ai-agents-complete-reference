#!/usr/bin/env python3
"""Levenshtein edit distance and similarity between two words

Usage: python3 levenshtein_distance_words.py [--help] [options]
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
    x,y=a.first,a.second; dp=list(range(len(y)+1))
    for i1,cx in enumerate(x,1):
        prev,dp[0]=dp[0],i1
        for j1,cy in enumerate(y,1):
            cur=dp[j1]; dp[j1]=min(dp[j1]+1,dp[j1-1]+1,prev+(cx!=cy)); prev=cur
    dist=dp[-1]; sim=1-dist/max(len(x),len(y),1)
    return f"distance: {dist}\nsimilarity: {sim:.4f}" 


def main():
    p = argparse.ArgumentParser(description='Levenshtein edit distance and similarity between two words')
    p.add_argument("--first", type=str, default='kitten', help='First word')
    p.add_argument("--second", type=str, default='sitting', help='Second word')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
