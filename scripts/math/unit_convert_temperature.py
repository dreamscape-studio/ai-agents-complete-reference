#!/usr/bin/env python3
# unit_convert_temperature.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 unit_convert_temperature.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert a temperature between Celsius, Fahrenheit and Kelvin.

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

def to_celsius(v, unit):
    return {"c": v, "f": (v - 32) * 5 / 9, "k": v - 273.15}[unit]
def from_celsius(v, unit):
    return {"c": v, "f": v * 9 / 5 + 32, "k": v + 273.15}[unit]
def run(a):
    result = from_celsius(to_celsius(a.value, a.from_unit), a.to_unit)
    return "%g %s = %.2f %s" % (a.value, a.from_unit.upper(), result, a.to_unit.upper())

def main():
    p = argparse.ArgumentParser(description='Convert a temperature between Celsius, Fahrenheit and Kelvin.')
    p.add_argument("value", type=float, help="Temperature value")
    p.add_argument("--from-unit", choices=["c", "f", "k"], default="c", help="Source unit (default c)")
    p.add_argument("--to-unit", choices=["c", "f", "k"], default="f", help="Target unit (default f)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
