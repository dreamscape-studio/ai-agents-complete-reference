#!/usr/bin/env python3
# capacitor_energy.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 capacitor_energy.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute charge and stored energy of a capacitor.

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
    c=a.capacitance_uf*1e-6; q=c*a.voltage; e=0.5*c*a.voltage**2
    return f"charge={q:.6f} C; stored energy={e:.6f} J"

def main():
    p = argparse.ArgumentParser(description='Compute charge and stored energy of a capacitor.')
    p.add_argument("--capacitance-uf", type=float, default=100, help='Capacitance microfarads')
    p.add_argument("--voltage", type=float, default=12, help='Voltage V')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
