#!/usr/bin/env python3
"""Count log lines by level and show the first error line

Usage: python3 log_level_counter_parse.py [--help] [options]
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
    lines=a.log.replace("\\n","\n").splitlines()
    cnt=Counter()
    for line in lines:
        m=re.match(r"(DEBUG|INFO|WARN|WARNING|ERROR|CRITICAL)\b",line)
        cnt[m.group(1) if m else "OTHER"]+=1
    first=next((l for l in lines if l.startswith("ERROR")),"none")
    return f"levels: {dict(cnt)}\nfirst error: {first}" 


def main():
    p = argparse.ArgumentParser(description='Count log lines by level and show the first error line')
    p.add_argument("--log", type=str, default='INFO start\\nWARN slow disk\\nERROR failed to open\\nINFO done\\nERROR timeout', help='Log lines')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
