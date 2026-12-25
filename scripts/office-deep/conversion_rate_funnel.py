#!/usr/bin/env python3
# conversion_rate_funnel.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 conversion_rate_funnel.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute funnel stage conversion rates.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
All arguments have demo defaults, so running with no arguments works.
"""
import argparse, math, sys
from pathlib import Path


def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    return f"visitor->signup={100*a.signups/max(a.visitors,1):.2f}%; signup->paying={100*a.paying/max(a.signups,1):.2f}%; overall={100*a.paying/max(a.visitors,1):.2f}%"

def main():
    p = argparse.ArgumentParser(description='Compute funnel stage conversion rates.')
    p.add_argument("--visitors", type=int, default=10000, help='Visitors')
    p.add_argument("--signups", type=int, default=1200, help='Signups')
    p.add_argument("--paying", type=int, default=180, help='Paying customers')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
