#!/usr/bin/env python3
# cumulative_percentage.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 cumulative_percentage.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Cumulative share of a total for sorted values.

Usage: python3 cumulative_percentage.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    xs=sorted([float(x) for x in a.numbers.split(",")],reverse=True); total=sum(xs); run=0; out=[]
    for x in xs:
        run+=x; out.append(round(run/total*100,1))
    return f"values_desc: {xs}\ncumulative_percent: {out}"


def main():
    p = argparse.ArgumentParser(description='Cumulative share of a total for sorted values')
    p.add_argument("--numbers", type=str, default='50,30,12,8', help='Comma-separated numbers')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
