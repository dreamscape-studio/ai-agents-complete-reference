#!/usr/bin/env python3
# project_budget_variance.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 project_budget_variance.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute project budget variance in money and percent.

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
    var=a.actual-a.budget; pct=100*var/max(a.budget,1e-9)
    return f"variance={var:+.2f} ({pct:+.2f}% vs budget)"

def main():
    p = argparse.ArgumentParser(description='Compute project budget variance in money and percent.')
    p.add_argument("--budget", type=float, default=100000, help='Budget')
    p.add_argument("--actual", type=float, default=112000, help='Actual spend')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
