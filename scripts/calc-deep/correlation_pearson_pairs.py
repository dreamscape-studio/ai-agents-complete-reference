#!/usr/bin/env python3
"""Compute Pearson correlation for paired observations

Usage: python3 correlation_pearson_pairs.py [--help] [options]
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
    pts=[tuple(map(float,p.split(":"))) for p in a.points.split(",")]
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]; mx=statistics.mean(xs); my=statistics.mean(ys)
    num=sum((x-mx)*(y-my) for x,y in pts)
    den=math.sqrt(sum((x-mx)**2 for x in xs)*sum((y-my)**2 for y in ys))
    return f"n: {len(pts)}\nPearson r: {num/den:.6f}" 


def main():
    p = argparse.ArgumentParser(description='Compute Pearson correlation for paired observations')
    p.add_argument("--points", type=str, default='1:2,2:4,3:5,4:4,5:6', help='x:y pairs')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
