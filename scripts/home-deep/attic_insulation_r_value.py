#!/usr/bin/env python3
# attic_insulation_r_value.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 attic_insulation_r_value.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute insulation R-value and heat flow through a ceiling.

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
    r=(a.thickness_cm/100)/max(a.conductivity,1e-12); q=a.area_m2*a.delta_c/max(r,1e-12)
    return f"R-value={r:.3f} m2K/W; heat flow approx {q:.1f} W"

def main():
    p = argparse.ArgumentParser(description='Compute insulation R-value and heat flow through a ceiling.')
    p.add_argument("--thickness-cm", type=float, default=25, help='Insulation thickness cm')
    p.add_argument("--conductivity", type=float, default=0.04, help='Thermal conductivity W/(m*K)')
    p.add_argument("--area-m2", type=float, default=60, help='Ceiling area m2')
    p.add_argument("--delta-c", type=float, default=20, help='Temperature difference C')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
