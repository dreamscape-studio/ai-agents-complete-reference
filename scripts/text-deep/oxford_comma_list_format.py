#!/usr/bin/env python3
"""Format items as a natural list with an Oxford comma

Usage: python3 oxford_comma_list_format.py [--help] [options]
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
    items=[x.strip() for x in a.items.split(",") if x.strip()]
    if len(items)<=1: out="".join(items)
    elif len(items)==2: out=f"{items[0]} and {items[1]}"
    else: out=", ".join(items[:-1])+", and "+items[-1]
    return out


def main():
    p = argparse.ArgumentParser(description='Format items as a natural list with an Oxford comma')
    p.add_argument("--items", type=str, default='apples,oranges,pears,plums', help='Comma-separated items')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
