#!/usr/bin/env python3
"""Split a utility bill by days each housemate was present

Usage: python3 utility_split_days_present.py [--help] [options]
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
    people=[(k,float(v)) for k,v in (x.split(":") for x in a.presence.split(","))]
    total=sum(v for _,v in people)
    return "\n".join(f"{name}: {a.bill*days/total:.2f}" for name,days in people)


def main():
    p = argparse.ArgumentParser(description='Split a utility bill by days each housemate was present')
    p.add_argument("--bill", type=float, default=180.0, help='Bill total')
    p.add_argument("--presence", type=str, default='Ada:30,Grace:22,Alan:30', help='name:days present pairs')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
