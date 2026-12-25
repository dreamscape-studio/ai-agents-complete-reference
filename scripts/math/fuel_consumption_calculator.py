#!/usr/bin/env python3
# fuel_consumption_calculator.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 fuel_consumption_calculator.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Fuel consumption and trip cost from distance and fuel used.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path


def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    if a.distance_km <= 0:
        raise SystemExit("error: distance must be positive")
    per100 = a.litres / a.distance_km * 100
    lines = ["consumption: %.2f L/100km" % per100,
             "economy: %.2f km/L" % (a.distance_km / a.litres if a.litres else 0)]
    if a.price_per_litre is not None:
        lines.append("fuel_cost: %.2f" % (a.litres * a.price_per_litre))
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description='Fuel consumption and trip cost from distance and fuel used.')
    p.add_argument("--distance-km", type=float, required=True, help="Distance in kilometres")
    p.add_argument("--litres", type=float, required=True, help="Fuel used in litres")
    p.add_argument("--price-per-litre", type=float, default=None, help="Optional fuel price")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
