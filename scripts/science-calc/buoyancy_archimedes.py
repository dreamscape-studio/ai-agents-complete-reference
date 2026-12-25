#!/usr/bin/env python3
# buoyancy_archimedes.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 buoyancy_archimedes.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute buoyant force on a submerged volume.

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
    f=a.fluid_density*a.volume_m3*a.gravity
    return f"buoyant force={f:.4f} N; displaced mass={a.fluid_density*a.volume_m3:.4f} kg"

def main():
    p = argparse.ArgumentParser(description='Compute buoyant force on a submerged volume.')
    p.add_argument("--volume-m3", type=float, default=0.01, help='Submerged volume m^3')
    p.add_argument("--fluid-density", type=float, default=1000, help='Fluid density kg/m^3')
    p.add_argument("--gravity", type=float, default=9.81, help='Gravity m/s^2')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
