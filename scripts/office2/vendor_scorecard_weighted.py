#!/usr/bin/env python3
"""Weighted vendor scorecard across price, quality, delivery and support

Usage: python3 vendor_scorecard_weighted.py [--help] [options]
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
    total=0; rows=[]
    for item in a.scores.split(","):
        name,score,weight=item.split(":"); contrib=float(score)*float(weight)/100; total+=contrib
        rows.append(f"{name}: score {score} weight {weight}% contributes {contrib:.2f}")
    return "\n".join(rows)+f"\nweighted score /5: {total:.3f} ({total/5*100:.1f}%)" 


def main():
    p = argparse.ArgumentParser(description='Weighted vendor scorecard across price, quality, delivery and support')
    p.add_argument("--scores", type=str, default='price:4:30,quality:5:30,delivery:3:25,support:4:15', help='criterion:score1-5:weight% pairs')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
