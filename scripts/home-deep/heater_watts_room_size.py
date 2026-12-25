#!/usr/bin/env python3
# heater_watts_room_size.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 heater_watts_room_size.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate heater watts needed for a room volume.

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
    vol=a.length_m*a.width_m*a.height_m
    return f"room volume={vol:.2f} m3; heater approx {vol*a.watts_per_m3:.0f} W"

def main():
    p = argparse.ArgumentParser(description='Estimate heater watts needed for a room volume.')
    p.add_argument("--length-m", type=float, default=4, help='Length m')
    p.add_argument("--width-m", type=float, default=3.5, help='Width m')
    p.add_argument("--height-m", type=float, default=2.7, help='Height m')
    p.add_argument("--watts-per-m3", type=float, default=40, help='Watts per m3 (insulation dependent)')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
