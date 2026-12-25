#!/usr/bin/env python3
# paper_size_a_series_dimensions.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 paper_size_a_series_dimensions.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Give A-series paper dimensions by number (A0-A6).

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
    sizes={0:(841,1189),1:(594,841),2:(420,594),3:(297,420),4:(210,297),5:(148,210),6:(105,148)}
    n=min(max(a.size_number,0),6); w,h=sizes[n]
    return f"A{n} = {w} x {h} mm ({w/25.4:.2f} x {h/25.4:.2f} in); area={w*h/1e6:.4f} m2"

def main():
    p = argparse.ArgumentParser(description='Give A-series paper dimensions by number (A0-A6).')
    p.add_argument("--size-number", type=int, default=4, help='A size number 0-6')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
