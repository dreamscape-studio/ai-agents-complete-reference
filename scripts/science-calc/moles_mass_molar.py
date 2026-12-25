#!/usr/bin/env python3
# moles_mass_molar.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 moles_mass_molar.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert mass to moles and number of particles.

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
    n=a.mass_g/max(a.molar_mass,1e-12)
    return f"moles={n:.6f} mol; particles={n*6.02214076e23:.4e}"

def main():
    p = argparse.ArgumentParser(description='Convert mass to moles and number of particles.')
    p.add_argument("--mass-g", type=float, default=18, help='Mass in grams')
    p.add_argument("--molar-mass", type=float, default=18.015, help='Molar mass g/mol')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
