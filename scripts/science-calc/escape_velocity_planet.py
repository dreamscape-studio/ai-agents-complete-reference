#!/usr/bin/env python3
# escape_velocity_planet.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 escape_velocity_planet.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute escape velocity from mass and radius.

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
    v=math.sqrt(2*6.67430e-11*a.mass_kg/max(a.radius_km*1000,1e-12))
    return f"escape velocity={v:.1f} m/s = {v/1000:.3f} km/s"

def main():
    p = argparse.ArgumentParser(description='Compute escape velocity from mass and radius.')
    p.add_argument("--mass-kg", type=float, default=5.972e+24, help='Planet mass kg')
    p.add_argument("--radius-km", type=float, default=6371, help='Planet radius km')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
