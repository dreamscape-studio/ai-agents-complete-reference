#!/usr/bin/env python3
# temperature_lapse_rate_altitude.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 temperature_lapse_rate_altitude.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate temperature at altitude using lapse rate.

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
    t=a.sea_level_temp_c-a.lapse_c_per_km*a.altitude_m/1000
    return f"temperature at {a.altitude_m:g} m approx {t:.2f} C"

def main():
    p = argparse.ArgumentParser(description='Estimate temperature at altitude using lapse rate.')
    p.add_argument("--sea-level-temp-c", type=float, default=30, help='Sea-level temperature C')
    p.add_argument("--altitude-m", type=float, default=2000, help='Altitude metres')
    p.add_argument("--lapse-c-per-km", type=float, default=6.5, help='Lapse rate C/km')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
