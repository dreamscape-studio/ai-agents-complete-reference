#!/usr/bin/env python3
# altitude_pressure_approx_geo.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 altitude_pressure_approx_geo.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Approximate air pressure at altitude (barometric formula).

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
    p=101325*(1-2.25577e-5*a.altitude_m)**5.25588 if a.altitude_m<11000 else 0.0
    return f"pressure approx {p:.1f} Pa ({p/100:.2f} hPa) at {a.altitude_m:g} m"

def main():
    p = argparse.ArgumentParser(description='Approximate air pressure at altitude (barometric formula).')
    p.add_argument("--altitude-m", type=float, default=2000, help='Altitude metres')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
