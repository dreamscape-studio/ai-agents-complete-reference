#!/usr/bin/env python3
"""Split a bonus pool by weighted performance scores

Usage: python3 bonus_pool_split_weighted.py [--help] [options]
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
    people=[(k,float(v)) for k,v in (x.split(":") for x in a.scores.split(","))]
    total_w=sum(w for _,w in people)
    return "\n".join(f"{name}: {a.pool*w/total_w:.2f}" for name,w in people)


def main():
    p = argparse.ArgumentParser(description='Split a bonus pool by weighted performance scores')
    p.add_argument("--pool", type=float, default=20000.0, help='Bonus pool')
    p.add_argument("--scores", type=str, default='Ada:5,Grace:4,Alan:3,Edsger:4', help='name:weight pairs')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
