#!/usr/bin/env python3
# window_heat_gain_solar.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 window_heat_gain_solar.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate solar heat gain through windows.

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
    w=a.window_area_m2*a.irradiance_w_m2*a.shgc
    return f"solar heat gain approx {w:.0f} W ({w/1000:.3f} kW)"

def main():
    p = argparse.ArgumentParser(description='Estimate solar heat gain through windows.')
    p.add_argument("--window-area-m2", type=float, default=6, help='Window area m2')
    p.add_argument("--irradiance-w-m2", type=float, default=500, help='Solar irradiance W/m2')
    p.add_argument("--shgc", type=float, default=0.6, help='Solar heat gain coefficient 0-1')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
