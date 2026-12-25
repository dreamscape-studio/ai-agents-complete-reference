#!/usr/bin/env python3
# ohms_law_calc.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 ohms_law_calc.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Apply Ohm's law to find voltage, current, resistance and power.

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
    r=max(a.resistance,1e-12); i=a.voltage/r; p=a.voltage*i
    return f"V={a.voltage:g} V, R={a.resistance:g} ohm -> I={i:.4f} A, P={p:.4f} W"

def main():
    p = argparse.ArgumentParser(description="Apply Ohm's law to find voltage, current, resistance and power.")
    p.add_argument("--voltage", type=float, default=12, help='Voltage in volts')
    p.add_argument("--resistance", type=float, default=4, help='Resistance in ohms')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
