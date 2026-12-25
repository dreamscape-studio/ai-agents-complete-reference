#!/usr/bin/env python3
# photon_energy.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 photon_energy.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute photon energy from wavelength in nanometres.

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
    e=6.62607015e-34*299792458/max(a.wavelength_nm*1e-9,1e-18); ev=e/1.602176634e-19
    return f"photon energy={e:.4e} J = {ev:.4f} eV at {a.wavelength_nm:g} nm"

def main():
    p = argparse.ArgumentParser(description='Compute photon energy from wavelength in nanometres.')
    p.add_argument("--wavelength-nm", type=float, default=550, help='Wavelength in nm')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
