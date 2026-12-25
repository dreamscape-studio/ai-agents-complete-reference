#!/usr/bin/env python3
# working_capital_ratio.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 working_capital_ratio.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute working capital and current ratio.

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
    wc=a.current_assets-a.current_liabilities; ratio=a.current_assets/max(a.current_liabilities,1e-9)
    return f"working capital={wc:.2f}; current ratio={ratio:.3f}"

def main():
    p = argparse.ArgumentParser(description='Compute working capital and current ratio.')
    p.add_argument("--current-assets", type=float, default=500000, help='Current assets')
    p.add_argument("--current-liabilities", type=float, default=320000, help='Current liabilities')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
