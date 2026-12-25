#!/usr/bin/env python3
# accounts_payable_days.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 accounts_payable_days.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute days payable outstanding.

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
    dpo=a.payables/max(a.annual_cogs,1e-9)*365
    return f"DPO={dpo:.1f} days"

def main():
    p = argparse.ArgumentParser(description='Compute days payable outstanding.')
    p.add_argument("--payables", type=float, default=90000, help='Accounts payable')
    p.add_argument("--annual-cogs", type=float, default=900000, help='Annual cost of goods sold')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
