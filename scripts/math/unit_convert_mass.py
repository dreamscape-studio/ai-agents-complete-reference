#!/usr/bin/env python3
# unit_convert_mass.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 unit_convert_mass.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert a mass between g, kg, tonnes, ounces and pounds.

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

KILOS = {"g": 0.001, "kg": 1.0, "t": 1000.0, "oz": 0.028349523125, "lb": 0.45359237}
def run(a):
    result = a.value * KILOS[a.from_unit] / KILOS[a.to_unit]
    return "%g %s = %.6g %s" % (a.value, a.from_unit, result, a.to_unit)

def main():
    p = argparse.ArgumentParser(description='Convert a mass between g, kg, tonnes, ounces and pounds.')
    p.add_argument("value", type=float, help="Mass value")
    p.add_argument("--from-unit", choices=["g","kg","t","oz","lb"], default="kg",
                   help="Source unit (default kg)")
    p.add_argument("--to-unit", choices=["g","kg","t","oz","lb"], default="lb",
                   help="Target unit (default lb)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
