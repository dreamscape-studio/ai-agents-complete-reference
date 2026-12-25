#!/usr/bin/env python3
"""Run-length encode a string and decode it back

Usage: python3 run_length_encode_decode.py [--help] [options]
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
    enc="".join(f"{len(list(g))}{ch}" for ch,g in __import__("itertools").groupby(a.text))
    dec="".join(int(n)*ch for n,ch in re.findall(r"(\d+)(.)",enc))
    return f"encoded: {enc}\ndecoded: {dec}\nround-trip ok: {dec==a.text}" 


def main():
    p = argparse.ArgumentParser(description='Run-length encode a string and decode it back')
    p.add_argument("--text", type=str, default='aaabbbbcdddddde', help='Text')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
