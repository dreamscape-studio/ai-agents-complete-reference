#!/usr/bin/env python3
"""Convert a sentence to Pig Latin

Usage: python3 pig_latin_convert.py [--help] [options]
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
    def conv(w):
        m=re.match(r"^([^aeiouAEIOU]*)(.*)$",w)
        return (m.group(2)+m.group(1)+"ay") if m.group(1) else w+"way"
    return " ".join(conv(w) for w in re.findall(r"[A-Za-z]+",a.text))


def main():
    p = argparse.ArgumentParser(description='Convert a sentence to Pig Latin')
    p.add_argument("--text", type=str, default='the quick brown fox', help='Sentence')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
