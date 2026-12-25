#!/usr/bin/env python3
# ideal_gas_law.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 ideal_gas_law.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Solve the ideal gas law for pressure given n, V and T.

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
    p=a.moles*8.314462618*a.temp_k/max(a.volume_l/1000,1e-12)
    return f"P={p:.2f} Pa = {p/101325:.4f} atm = {p/100000:.4f} bar"

def main():
    p = argparse.ArgumentParser(description='Solve the ideal gas law for pressure given n, V and T.')
    p.add_argument("--moles", type=float, default=1, help='Amount in moles')
    p.add_argument("--volume-l", type=float, default=22.4, help='Volume in litres')
    p.add_argument("--temp-k", type=float, default=273.15, help='Temperature in kelvin')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
