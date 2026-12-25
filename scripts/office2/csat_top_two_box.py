#!/usr/bin/env python3
"""Customer satisfaction top-two-box score from a 1-5 rating distribution

Usage: python3 csat_top_two_box.py [--help] [options]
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
    dist={int(k):int(v) for k,v in (x.split(":") for x in a.counts.split(","))}
    total=sum(dist.values()); mean=sum(k*v for k,v in dist.items())/total
    top2=(dist.get(5,0)+dist.get(4,0))/total*100
    return f"responses: {total}\nmean rating: {mean:.3f}\ntop-two-box (4-5): {top2:.1f}%" 


def main():
    p = argparse.ArgumentParser(description='Customer satisfaction top-two-box score from a 1-5 rating distribution')
    p.add_argument("--counts", type=str, default='5:120,4:80,3:30,2:12,1:8', help='rating:count pairs')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
