#!/usr/bin/env python3
# earned_value_schedule_variance.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 earned_value_schedule_variance.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute earned-value schedule and cost variance.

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
    sv=a.earned_value-a.planned_value; cv=a.earned_value-a.actual_cost
    return f"SV={sv:+.2f} (SPI={a.earned_value/max(a.planned_value,1e-9):.3f}); CV={cv:+.2f} (CPI={a.earned_value/max(a.actual_cost,1e-9):.3f})"

def main():
    p = argparse.ArgumentParser(description='Compute earned-value schedule and cost variance.')
    p.add_argument("--planned-value", type=float, default=50000, help='Planned value')
    p.add_argument("--earned-value", type=float, default=45000, help='Earned value')
    p.add_argument("--actual-cost", type=float, default=48000, help='Actual cost')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
