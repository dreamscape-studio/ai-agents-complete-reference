#!/usr/bin/env python3
# toilet_flush_water_monthly.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 toilet_flush_water_monthly.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate monthly toilet water use.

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
    total=a.flush_litres*a.flushes_per_day*a.days
    return f"monthly use={total:.0f} L ({total/1000:.3f} m3)"

def main():
    p = argparse.ArgumentParser(description='Estimate monthly toilet water use.')
    p.add_argument("--flush-litres", type=float, default=6, help='Litres per flush')
    p.add_argument("--flushes-per-day", type=float, default=15, help='Flushes per day household')
    p.add_argument("--days", type=int, default=30, help='Days')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
