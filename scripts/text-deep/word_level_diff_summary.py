#!/usr/bin/env python3
"""Word-level diff opcodes between two versions of a sentence

Usage: python3 word_level_diff_summary.py [--help] [options]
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
    import difflib
    x=a.old.split(); y=a.new.split(); sm=difflib.SequenceMatcher(None,x,y)
    rows=[f"{tag}: {' '.join(x[i1:i2])!r} -> {' '.join(y[j1:j2])!r}" for tag,i1,i2,j1,j2 in sm.get_opcodes() if tag!="equal"]
    return f"similarity ratio: {sm.ratio():.4f}\nchanges:\n" + ("\n".join(rows) or "none")


def main():
    p = argparse.ArgumentParser(description='Word-level diff opcodes between two versions of a sentence')
    p.add_argument("--old", type=str, default='the report is ready for review today', help='Old text')
    p.add_argument("--new", type=str, default='the final report is ready for approval today', help='New text')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
