#!/usr/bin/env python3
# specific_heat_temp_change.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 specific_heat_temp_change.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Find temperature change from heat input and specific heat.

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
    dt=a.heat_j/max(a.mass_kg*a.specific_heat,1e-12)
    return f"temperature change={dt:.4f} C"

def main():
    p = argparse.ArgumentParser(description='Find temperature change from heat input and specific heat.')
    p.add_argument("--heat-j", type=float, default=209300, help='Heat input J')
    p.add_argument("--mass-kg", type=float, default=1, help='Mass kg')
    p.add_argument("--specific-heat", type=float, default=4186, help='Specific heat J/(kg*C)')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
