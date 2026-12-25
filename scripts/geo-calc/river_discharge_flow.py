#!/usr/bin/env python3
# river_discharge_flow.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 river_discharge_flow.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute river discharge from cross-section and velocity.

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
    q=a.width_m*a.mean_depth_m*a.velocity_ms
    return f"discharge Q={q:.2f} m3/s ({q*86400:.0f} m3/day)"

def main():
    p = argparse.ArgumentParser(description='Compute river discharge from cross-section and velocity.')
    p.add_argument("--width-m", type=float, default=30, help='River width m')
    p.add_argument("--mean-depth-m", type=float, default=2.5, help='Mean depth m')
    p.add_argument("--velocity-ms", type=float, default=1.2, help='Mean velocity m/s')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
