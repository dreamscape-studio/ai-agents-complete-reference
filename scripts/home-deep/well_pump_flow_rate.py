#!/usr/bin/env python3
# well_pump_flow_rate.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 well_pump_flow_rate.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert well pump flow between units and daily volume.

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
    daily=a.flow_litres_per_min*60*a.hours_per_day
    return f"flow={a.flow_litres_per_min*60:.0f} L/h; daily volume at {a.hours_per_day:g} h={daily:.0f} L"

def main():
    p = argparse.ArgumentParser(description='Convert well pump flow between units and daily volume.')
    p.add_argument("--flow-litres-per-min", type=float, default=30, help='Flow litres/min')
    p.add_argument("--hours-per-day", type=float, default=2, help='Pumping hours/day')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
