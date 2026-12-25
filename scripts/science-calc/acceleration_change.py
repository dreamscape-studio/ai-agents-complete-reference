#!/usr/bin/env python3
# acceleration_change.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 acceleration_change.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute acceleration from velocity change over time.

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
    acc=(a.v_final-a.v_initial)/max(a.seconds,1e-12); dist=(a.v_initial+a.v_final)/2*a.seconds
    return f"acceleration={acc:.4f} m/s^2 ({acc/9.81:.3f} g); distance={dist:.3f} m"

def main():
    p = argparse.ArgumentParser(description='Compute acceleration from velocity change over time.')
    p.add_argument("--v-initial", type=float, default=0, help='Initial velocity m/s')
    p.add_argument("--v-final", type=float, default=27.8, help='Final velocity m/s')
    p.add_argument("--seconds", type=float, default=10, help='Time seconds')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
