#!/usr/bin/env python3
"""Simple lexicon sentiment score with matched positive and negative words

Usage: python3 sentiment_lexicon_score.py [--help] [options]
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
    pos={"great","fast","good","excellent","happy","love","best","easy"}
    neg={"slow","buggy","bad","terrible","hate","worst","hard","broken"}
    w=re.findall(r"[a-z']+",a.text.lower()); p=[x for x in w if x in pos]; n=[x for x in w if x in neg]
    score=(len(p)-len(n))/max(1,len(p)+len(n))
    return f"positive: {p}\nnegative: {n}\nscore -1..1: {score:.4f}" 


def main():
    p = argparse.ArgumentParser(description='Simple lexicon sentiment score with matched positive and negative words')
    p.add_argument("--text", type=str, default='a great fast tool but a slow and buggy update', help='Text')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
