#!/usr/bin/env python3
# dilution_c1v1.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 dilution_c1v1.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Solve dilution C1V1=C2V2 for the stock volume needed.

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
    v1=a.target_conc*a.target_volume_ml/max(a.stock_conc,1e-12)
    return f"use {v1:.3f} mL stock + {a.target_volume_ml-v1:.3f} mL solvent for {a.target_volume_ml:g} mL"

def main():
    p = argparse.ArgumentParser(description='Solve dilution C1V1=C2V2 for the stock volume needed.')
    p.add_argument("--stock-conc", type=float, default=10, help='Stock concentration')
    p.add_argument("--target-conc", type=float, default=1, help='Target concentration')
    p.add_argument("--target-volume-ml", type=float, default=500, help='Target volume mL')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
