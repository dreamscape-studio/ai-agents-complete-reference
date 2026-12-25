#!/usr/bin/env python3
"""Burrows-Wheeler transform of a string with end marker

Usage: python3 burrows_wheeler_transform.py [--help] [options]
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
    t=a.text+"$"; rotations=sorted(t[k:]+t[:k] for k in range(len(t)))
    bwt="".join(r[-1] for r in rotations)
    return f"input: {t}\nBWT: {bwt}\nrotations:\n" + "\n".join(rotations)


def main():
    p = argparse.ArgumentParser(description='Burrows-Wheeler transform of a string with end marker')
    p.add_argument("--text", type=str, default='banana', help='Text')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
