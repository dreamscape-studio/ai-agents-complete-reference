#!/usr/bin/env python3
# unit_convert_length.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 unit_convert_length.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert a length between mm, cm, m, km, inches, feet, yards and miles.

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

METRES = {"mm": 0.001, "cm": 0.01, "m": 1.0, "km": 1000.0, "in": 0.0254,
          "ft": 0.3048, "yd": 0.9144, "mi": 1609.344}
def run(a):
    result = a.value * METRES[a.from_unit] / METRES[a.to_unit]
    return "%g %s = %.6g %s" % (a.value, a.from_unit, result, a.to_unit)

def main():
    p = argparse.ArgumentParser(description='Convert a length between mm, cm, m, km, inches, feet, yards and miles.')
    p.add_argument("value", type=float, help="Length value")
    p.add_argument("--from-unit", choices=["mm","cm","m","km","in","ft","yd","mi"], default="m",
                   help="Source unit (default m)")
    p.add_argument("--to-unit", choices=["mm","cm","m","km","in","ft","yd","mi"], default="ft",
                   help="Target unit (default ft)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
