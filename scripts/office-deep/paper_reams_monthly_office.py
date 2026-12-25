#!/usr/bin/env python3
# paper_reams_monthly_office.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 paper_reams_monthly_office.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate monthly paper reams and boxes.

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
    pages=a.pages_per_day*a.workdays; reams=math.ceil(pages/max(a.pages_per_ream,1))
    return f"pages/month={pages}; reams={reams}; boxes of 5 reams={math.ceil(reams/5)}"

def main():
    p = argparse.ArgumentParser(description='Estimate monthly paper reams and boxes.')
    p.add_argument("--pages-per-day", type=int, default=800, help='Pages printed per day')
    p.add_argument("--workdays", type=int, default=22, help='Workdays per month')
    p.add_argument("--pages-per-ream", type=int, default=500, help='Pages per ream')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
