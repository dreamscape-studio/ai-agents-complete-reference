#!/usr/bin/env python3
# torque_force_lever.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 torque_force_lever.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute torque from force, lever arm and angle.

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
    t=a.force_n*a.lever_m*math.sin(math.radians(a.angle_deg))
    return f"torque={t:.4f} N*m"

def main():
    p = argparse.ArgumentParser(description='Compute torque from force, lever arm and angle.')
    p.add_argument("--force-n", type=float, default=50, help='Force N')
    p.add_argument("--lever-m", type=float, default=0.4, help='Lever arm metres')
    p.add_argument("--angle-deg", type=float, default=90, help='Angle degrees')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
