#!/usr/bin/env python3
# erosion_soil_loss_rusle_simple.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 erosion_soil_loss_rusle_simple.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Simplified RUSLE soil-loss estimate A=R*K*LS*C*P.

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
    loss=a.r_factor*a.k_factor*a.ls_factor*a.c_factor*a.p_factor
    return f"estimated soil loss A={loss:.3f} t/ha/year (simplified RUSLE inputs supplied by user)"

def main():
    p = argparse.ArgumentParser(description='Simplified RUSLE soil-loss estimate A=R*K*LS*C*P.')
    p.add_argument("--r-factor", type=float, default=100, help='Rainfall erosivity R')
    p.add_argument("--k-factor", type=float, default=0.03, help='Soil erodibility K')
    p.add_argument("--ls-factor", type=float, default=1.2, help='Slope length/steepness LS')
    p.add_argument("--c-factor", type=float, default=0.2, help='Cover factor C')
    p.add_argument("--p-factor", type=float, default=1.0, help='Practice factor P')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
