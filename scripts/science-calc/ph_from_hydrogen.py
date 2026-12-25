#!/usr/bin/env python3
# ph_from_hydrogen.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 ph_from_hydrogen.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute pH and pOH from hydrogen-ion concentration.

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
    ph=-math.log10(max(a.h_concentration,1e-300)); poh=14-ph
    return f"[H+]={a.h_concentration:g} mol/L -> pH={ph:.3f}, pOH={poh:.3f}"

def main():
    p = argparse.ArgumentParser(description='Compute pH and pOH from hydrogen-ion concentration.')
    p.add_argument("--h-concentration", type=float, default=0.001, help='[H+] in mol/L')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
