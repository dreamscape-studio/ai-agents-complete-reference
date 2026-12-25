#!/usr/bin/env python3
"""Sanitise a filename for Windows and POSIX, handling reserved names

Usage: python3 filename_sanitize_windows.py [--help] [options]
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
    out=re.sub(r'[<>:"/\\|?*\x00-\x1f]',"_",a.name).strip(" .")
    stem=out.rsplit(".",1)[0].upper()
    if stem in {"CON","PRN","AUX","NUL"} or re.fullmatch(r"(COM|LPT)[1-9]",stem): out="_"+out
    return f"original: {a.name}\nsanitised: {out}" 


def main():
    p = argparse.ArgumentParser(description='Sanitise a filename for Windows and POSIX, handling reserved names')
    p.add_argument("--name", type=str, default='CON: report<final>?.txt', help='Proposed filename')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
