#!/usr/bin/env python3
# sun_angle_latitude_season.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 sun_angle_latitude_season.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Approximate noon sun altitude from latitude and declination.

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
    alt=90-abs(a.latitude-a.declination_deg)
    return f"noon sun altitude approx {alt:.2f} degrees"

def main():
    p = argparse.ArgumentParser(description='Approximate noon sun altitude from latitude and declination.')
    p.add_argument("--latitude", type=float, default=30, help='Latitude degrees')
    p.add_argument("--declination-deg", type=float, default=23.44, help='Solar declination degrees (+23.44 solstice)')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
