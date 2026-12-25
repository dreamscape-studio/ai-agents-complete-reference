#!/usr/bin/env python3
# gcd_lcm_calculator.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 gcd_lcm_calculator.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Greatest common divisor and least common multiple of integers.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import math
from functools import reduce

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    if len(a.numbers) < 2:
        raise SystemExit("error: give at least two integers")
    g = reduce(math.gcd, a.numbers)
    l = reduce(math.lcm, a.numbers)
    return "gcd: %d\nlcm: %d" % (g, l)

def main():
    p = argparse.ArgumentParser(description='Greatest common divisor and least common multiple of integers.')
    p.add_argument("numbers", nargs="+", type=int, help="Two or more integers")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
