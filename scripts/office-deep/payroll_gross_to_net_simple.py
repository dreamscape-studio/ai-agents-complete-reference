#!/usr/bin/env python3
# payroll_gross_to_net_simple.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 payroll_gross_to_net_simple.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Simple gross-to-net pay estimate with flat deductions.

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
    net=a.gross_monthly*(1-(a.tax_percent+a.social_percent)/100)-a.other_deductions
    return f"net approx {net:.2f} (flat-rate estimate, not tax advice)"

def main():
    p = argparse.ArgumentParser(description='Simple gross-to-net pay estimate with flat deductions.')
    p.add_argument("--gross-monthly", type=float, default=4000, help='Gross monthly pay')
    p.add_argument("--tax-percent", type=float, default=20, help='Tax percent')
    p.add_argument("--social-percent", type=float, default=8, help='Social contributions percent')
    p.add_argument("--other-deductions", type=float, default=50, help='Other deductions')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
