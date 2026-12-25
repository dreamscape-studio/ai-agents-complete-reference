#!/usr/bin/env python3
# overtime_hours_cost_office.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 overtime_hours_cost_office.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute overtime premium cost for a team.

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
    total=a.people*a.overtime_hours_each*a.hourly_rate*a.premium_multiplier
    premium=a.people*a.overtime_hours_each*a.hourly_rate*(a.premium_multiplier-1)
    return f"overtime cost={total:.2f}; premium portion={premium:.2f}"

def main():
    p = argparse.ArgumentParser(description='Compute overtime premium cost for a team.')
    p.add_argument("--people", type=int, default=8, help='People')
    p.add_argument("--overtime-hours-each", type=float, default=5, help='Overtime hours each')
    p.add_argument("--hourly-rate", type=float, default=30, help='Base hourly rate')
    p.add_argument("--premium-multiplier", type=float, default=1.5, help='Overtime multiplier')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
