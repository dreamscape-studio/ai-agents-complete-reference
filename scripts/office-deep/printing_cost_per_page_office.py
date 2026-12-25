#!/usr/bin/env python3
# printing_cost_per_page_office.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 printing_cost_per_page_office.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute true cost per printed page.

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
    cpp=a.toner_cost/max(a.toner_yield_pages,1)+a.paper_cost_per_page
    return f"cost per page approx {cpp:.4f}; per 1000 pages={cpp*1000:.2f}"

def main():
    p = argparse.ArgumentParser(description='Compute true cost per printed page.')
    p.add_argument("--toner-cost", type=float, default=90, help='Toner cartridge cost')
    p.add_argument("--toner-yield-pages", type=int, default=3000, help='Toner yield pages')
    p.add_argument("--paper-cost-per-page", type=float, default=0.01, help='Paper cost per page')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
