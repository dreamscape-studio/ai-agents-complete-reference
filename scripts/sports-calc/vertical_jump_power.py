#!/usr/bin/env python3
# vertical_jump_power.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 vertical_jump_power.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate peak power from vertical jump (Sayers formula).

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
    power=60.7*a.jump_cm+45.3*a.mass_kg-2055
    return f"estimated peak power={power:.0f} W (Sayers equation)"

def main():
    p = argparse.ArgumentParser(description='Estimate peak power from vertical jump (Sayers formula).')
    p.add_argument("--jump-cm", type=float, default=50, help='Jump height cm')
    p.add_argument("--mass-kg", type=float, default=75, help='Body mass kg')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
