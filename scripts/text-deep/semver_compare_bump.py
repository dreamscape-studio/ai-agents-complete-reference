#!/usr/bin/env python3
"""Compare two semantic versions and show major/minor/patch bumps

Usage: python3 semver_compare_bump.py [--help] [options]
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
    def parse(v): return tuple(int(x) for x in v.split("-")[0].split("."))
    c,o=parse(a.current),parse(a.other)
    rel="older than" if c<o else ("newer than" if c>o else "equal to")
    return (f"{a.current} is {rel} {a.other}\nnext major: {c[0]+1}.0.0\n"
            f"next minor: {c[0]}.{c[1]+1}.0\nnext patch: {c[0]}.{c[1]}.{c[2]+1}")


def main():
    p = argparse.ArgumentParser(description='Compare two semantic versions and show major/minor/patch bumps')
    p.add_argument("--current", type=str, default='1.4.2', help='Current version')
    p.add_argument("--other", type=str, default='1.10.0', help='Version to compare')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
