#!/usr/bin/env python3
# density_mass_volume.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 density_mass_volume.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute density and specific gravity from mass and volume.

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
    d=a.mass_kg/max(a.volume_m3,1e-12)
    return f"density={d:.4f} kg/m^3 ({d/1000:.4f} g/cm^3); specific gravity={d/1000:.4f}"

def main():
    p = argparse.ArgumentParser(description='Compute density and specific gravity from mass and volume.')
    p.add_argument("--mass-kg", type=float, default=7.8, help='Mass in kg')
    p.add_argument("--volume-m3", type=float, default=0.001, help='Volume in m^3')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
