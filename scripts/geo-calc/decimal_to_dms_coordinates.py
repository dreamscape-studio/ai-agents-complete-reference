#!/usr/bin/env python3
# decimal_to_dms_coordinates.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 decimal_to_dms_coordinates.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert decimal degrees to degrees/minutes/seconds.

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
    sign="-" if a.decimal_degrees<0 else ""; v=abs(a.decimal_degrees)
    d=int(v); m_full=(v-d)*60; m=int(m_full); s=(m_full-m)*60
    return f"{sign}{d} deg {m} min {s:.2f} sec"

def main():
    p = argparse.ArgumentParser(description='Convert decimal degrees to degrees/minutes/seconds.')
    p.add_argument("--decimal-degrees", type=float, default=30.0444, help='Decimal degrees')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
