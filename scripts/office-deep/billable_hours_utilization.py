#!/usr/bin/env python3
# billable_hours_utilization.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 billable_hours_utilization.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute billable utilisation and revenue per available hour.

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
    util=100*a.billable_hours/max(a.available_hours,1e-9); rev=a.billable_hours*a.hourly_rate
    return f"billable utilisation={util:.2f}%; revenue={rev:.2f}; per available hour={rev/max(a.available_hours,1e-9):.2f}"

def main():
    p = argparse.ArgumentParser(description='Compute billable utilisation and revenue per available hour.')
    p.add_argument("--billable-hours", type=float, default=120, help='Billable hours/month')
    p.add_argument("--available-hours", type=float, default=160, help='Available hours/month')
    p.add_argument("--hourly-rate", type=float, default=90, help='Billing rate per hour')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
