#!/usr/bin/env python3
# geohash_cell_size.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 geohash_cell_size.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Approximate geohash cell dimensions by length.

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
    table={1:(5000,5000),2:(1250,625),3:(156,156),4:(39.1,19.5),5:(4.89,4.89),6:(1.22,0.61),7:(0.153,0.153),8:(0.0382,0.0191),9:(0.00477,0.00477),10:(0.00119,0.000596),11:(0.000149,0.000149),12:(0.0000372,0.0000186)}
    n=min(max(a.length,1),12); w,h=table[n]
    return f"geohash length {n}: cell approx {w:g} km x {h:g} km"

def main():
    p = argparse.ArgumentParser(description='Approximate geohash cell dimensions by length.')
    p.add_argument("--length", type=int, default=6, help='Geohash length 1-12')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
